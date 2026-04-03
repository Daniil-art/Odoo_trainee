from odoo import models, api

class BaseOverride(models.AbstractModel):
    _inherit = 'base'

    @api.model
    def get_views(self, views, options=None):
        res = super().get_views(views, options)
        
        # 1. replacement in field descriptions
        if 'models' in res:
            for model_name, model_data in res['models'].items():
                if 'fields' in model_data:
                    for field_name, field_def in model_data['fields'].items():
                        if field_def.get('string') == 'Customer':
                            field_def['string'] = 'Partner'
                        elif field_def.get('string') == 'Customers':
                            field_def['string'] = 'Partners'

        # 2. replacement in xml architecture 
        if 'views' in res and 'form' in res['views']:
            arch = res['views']['form'].get('arch', '')
            if arch:
                # change the capital letter everywhere in the form code. 
                # this will automatically change “Customer Invoice” to “Partner Invoice”.
                arch = arch.replace('Customer', 'Partner')
                
                res['views']['form']['arch'] = arch

        return res