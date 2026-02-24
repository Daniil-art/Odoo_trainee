from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class ResPartner(models.Model): 
    _inherit = 'res.partner'

    is_primary = fields.Boolean(string="Is Primary Contact")

    @api.constrains('is_primary', 'parent_id')
    def _check_single_primary(self):
        for record in self: 
            if record.is_primary and record.parent_id: 
                siblings = self.search([
                    ('parent_id', '=', record.parent_id.id),
                    ('is_primary', '=', True), 
                    ('id', '!=', record.id)
                ])
                if siblings:
                    raise ValidationError("This company already has a Primary Contact")
    
    def unlink(self): 
        for record in self: 
            if record.is_primary and record.parent_id:
                total_contacts = self.search_count([('parent_id', '=', record.parent_id.id)])

                if total_contacts == 1:
                    raise ValidationError("You cannot delete the only Primary Contact!")
                
        return super(ResPartner, self).unlink()
    








