from odoo import models, fields, api

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    # 1. Add a check mark to the line
    is_express = fields.Boolean(string="Express Delivery")

    # Field for L4
    express_picking_name = fields.Char(string="Express Picking", compute="_compute_express_picking")


    def _compute_express_picking(self):
        for line in self: 
            # If the check mark is set and warehouse movements have already been created
            if line.is_express and line.move_ids:
                # Take the name of the delivery document (picking)
                picking = line.move_ids.mapped('picking_id')
                # If there is a delivery, we write its name, otherwise leave it blank.
                line.express_picking_name = picking[0].name if picking else ""
            else:
                line.express_picking_name = ""

    # 2. intervene in the creation of delivery (L3)
    def _prepare_procurement_values(self, group_id=False):
        """
        This method is called before creating a task for the warehouse.
        Here can replace the Group (group_id) to split deliveries.
        """
        # First,  obtain the standard values
        values = super(SaleOrderLine, self)._prepare_procurement_values(group_id)
        
        # If the Express checkbox is selected
        if self.is_express:
            # checking whether there is already a special team for this order
            express_group_name = f"{self.order_id.name}/Express"
            
            # looking to see if it has already been created.
            group = self.env['procurement.group'].search([
                ('name', '=', express_group_name),
                ('sale_id', '=', self.order_id.id) # Link to order
            ], limit=1)
            
            # If not, we create it.
            if not group:
                group = self.env['procurement.group'].create({
                    'name': express_group_name,
                    'move_type': self.order_id.picking_policy,
                    'sale_id': self.order_id.id,
                    'partner_id': self.order_id.partner_shipping_id.id,
                })
            
            # Replace the group in the values
            values['group_id'] = group
            
        return values

    def action_open_split_wizard(self):
        self.ensure_one()
        return {
            'name': 'Split Line',
            'type': 'ir.actions.act_window',
            'res_model': 'sale.line.split.wizard',
            'view_mode': 'form',
            'target': 'new',
            # Pass the ID of the current row to the wizard
            'context': {'default_sale_line_id': self.id}
        }