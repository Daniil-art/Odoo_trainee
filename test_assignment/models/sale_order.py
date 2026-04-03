from odoo import models, fields, api
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    # Temp solution L5 ex1
    # partner_id = fields.Many2one('res.partner', string="Partner")

    @api.constrains('order_line')
    def _check_unique_product_lines(self):
        for order in self:
            products = []
            for line in order.order_line:
                if line.product_id:
                    if line.product_id.id in products:
                        raise ValidationError(f"Product '{line.product_id.name}' is already added! You cannot select it twice.")
                    products.append(line.product_id.id)