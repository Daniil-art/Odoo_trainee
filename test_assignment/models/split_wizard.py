from odoo import models, fields, api
from odoo.exceptions import ValidationError

class SaleLineSplitWizard(models.TransientModel):
    _name = 'sale.line.split.wizard'
    _description = 'Wizard to split sale order line'

    # This rule will replace the word throughout the entire system.
    sale_line_id = fields.Many2one('sale.order.line', required=True)
    original_qty = fields.Float(related='sale_line_id.product_uom_qty', string="Original Quantity")
    
    # Table inside the wizard (how many new rows to create)
    split_item_ids = fields.One2many('sale.line.split.item', 'wizard_id', string="Split Items")

    def action_apply_split(self):
        self.ensure_one()
        
        # We calculate how much they want to cut off.
        total_split_qty = sum(self.split_item_ids.mapped('quantity'))
        
        if total_split_qty <= 0:
            raise ValidationError("You must add at least one split line with quantity > 0.")
        if total_split_qty > self.original_qty:
            raise ValidationError("You cannot split more than the original quantity!")

        # 1. Create new rows (copy the original, but with a new quantity)
        new_lines_count = 0
        for item in self.split_item_ids:
            if item.quantity > 0:
                self.sale_line_id.copy({
                    'product_uom_qty': item.quantity,
                    'order_id': self.sale_line_id.order_id.id # Clearly indicate the order
                })
                new_lines_count += 1

        # 2. Reduce the quantity in the original line
        remaining_qty = self.original_qty - total_split_qty
        
        # If the original string remains empty (split to zero), delete it.
        if remaining_qty == 0:
            self.sale_line_id.unlink()
            total_lines_now = new_lines_count
        else:
            self.sale_line_id.product_uom_qty = remaining_qty
            total_lines_now = new_lines_count + 1 # New + original balance

        # 3. Write a message in the order chat
        # self.env.user.name - takes the name of the current user (who pressed the button)
        message = f"Splited into {total_lines_now} lines by {self.env.user.name}"
        self.sale_line_id.order_id.message_post(body=message)

# Auxiliary model for strings inside wizards
class SaleLineSplitItem(models.TransientModel):
    _name = 'sale.line.split.item'
    _description = 'Split Item line'

    wizard_id = fields.Many2one('sale.line.split.wizard')
    quantity = fields.Float(string="Quantity to separate", required=True, default=1.0)