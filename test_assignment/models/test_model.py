from odoo import models, fields, api

class TestModel(models.Model):
    _name = 'test.model'
    _description = 'Test Model for L1'

    # Task 1 и 1.1
    name = fields.Char(string="Name", required=True)
    text = fields.Char(string="Text Field")
    check1 = fields.Boolean(string="Test 1")
    check2 = fields.Boolean(string="Test 2")
    check_all = fields.Boolean(string="Select all")
    
    select1 = fields.Selection([
        ('1', '1'), ('2', '2'), ('3', '3')
    ], string="Select 1")
    
    select2 = fields.Selection([
        ('4', '4'), ('5', '5'), ('6', '6')
    ], string="Select 2")

    boolean1 = fields.Boolean("1")
    boolean2 = fields.Boolean("2")
    boolean3 = fields.Boolean("3")
    boolean4 = fields.Boolean("4")
    boolean5 = fields.Boolean("5")
    boolean6 = fields.Boolean("6")
    boolean7 = fields.Boolean("7")
    boolean8 = fields.Boolean("8")
    boolean9 = fields.Boolean("9")

    # Task 6
    is_company = fields.Boolean(string="Is Company")

    # Task 3 (Check All)
    @api.onchange('check_all')
    def _onchange_check_all(self):

        val1 = "[Test 1]"
        val2 = "{Test 2}"


        if self.check_all:
            if self.check1 and self.check2:
                return

            self.check1 = self.check2 = True
            self.text = f"{val1} {val2}"

        elif self.check1 and self.check2:
            self.check1 = self.check2  = False
            self.text = ""

    @api.onchange('check1', 'check2')
    def _onchange_checks(self):
        if self.check1 and self.check2:
            self.check_all = True        
        else:
            self.check_all = False


        val1 = "[Test 1]"
        val2 = "{Test 2}"

        current_text = self.text if self.text else ""

        if self.check1:
            if val1 not in current_text:
                current_text = (current_text + " " + val1).strip()
        else:
            if val1 in current_text:
                current_text = current_text.replace(val1, "").strip()

        if self.check2:
            if val2 not in current_text:
                current_text = (current_text + " " + val2).strip()
        else:
            if val2 in current_text:
                current_text = current_text.replace(val2, "").strip()

        self.text = current_text.replace("  ", " ")

        
    # Task 4
    # @api.onchange('check1', 'check2')
    # def _onchange_text_tags(self):
    #     tags = []
    #     if self.check1:
    #         tags.append("[Test 1]")
    #     if self.check2:
    #         tags.append("{Test 2}")
        
    #     # clear old teg and adds new
    #     self.text = " ".join(tags)

    # Task 6
    def action_create_partner(self):
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'res.partner',
            'view_mode': 'form',
            'target': 'new', # Open in new model window
            'context': {
                'default_name': self.name,
                'default_is_company': self.is_company,
            }
        }
    

    # Task 7
    def action_open_wizard(self):
        return {
        'name': 'Create Partner Wizard',
        'type': 'ir.actions.act_window',
        'res_model': 'create.partner.wizard',
        'view_mode': 'form',
        'target': 'new', 
        }