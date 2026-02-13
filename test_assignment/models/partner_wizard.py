from odoo import models, fields, api

class CreatePartnerWizard(models.TransientModel):
    _name = 'create.partner.wizard'
    _description = 'Wizard to Create Partner'

    name = fields.Char(string="Name", required=True)
    is_company = fields.Boolean(string="Is Company")

    def action_create_partner(self):
        # Create partner in standart model res.partner
        new_partner = self.env['res.partner'].create({
            'name': self.name,
            'is_company': self.is_company,
        })

        # Return action, that will redirect us to new partner form
        return {
            'name': 'Created Partner',
            'type': 'ir.actions.act_window',
            'res_model': 'res.partner',
            'res_id': new_partner.id, # ID of created record
            'view_mode': 'form',
            'target': 'current', # Open in corrent window not modal
        }