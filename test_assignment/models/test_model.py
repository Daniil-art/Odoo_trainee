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


    line_ids = fields.One2many('test.model.line', 'test_id', string="Lines")
    # state = fields.Selection([('draft', 'Draft'), ('confirmed', 'Confirmed')], default='draft')

    # 3. Statuses (Selection)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
    ], string="Status", default='draft', required=True)

    # 4. Discount (Affects all lines)
    discount = fields.Float(string="Discount (%)", default=0.0)

    # 2. Summary fields (Calculated)
    total_quantity = fields.Integer(string="Total Items", compute="_compute_totals", store=True)
    total_amount = fields.Float(string="Total Amount", compute="_compute_totals", store=True)

    @api.depends('line_ids.subtotal', 'line_ids.quantity')
    def _compute_totals(self):
        for record in self:
            # Summarize data from all lines
            record.total_quantity = sum(line.quantity for line in record.line_ids)
            record.total_amount = sum(line.subtotal for line in record.line_ids)

    # Buttons for changing status
    def action_confirm(self):
        self.state = 'confirmed'

    def action_draft(self):
        self.state = 'draft'

    # Task 5: Discount validation
    @api.constrains('discount')
    def _check_discount(self):
        for record in self:
            if record.discount < 0 or record.discount > 100:
                raise models.ValidationError("Discount must be between 0 and 100!")


    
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
    # Task 4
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
    
class TestModelLine(models.Model):
    _name = 'test.model.line'
    _description = 'Test Model Line'

    # Relatiobship with the parent
    test_id = fields.Many2one('test.model', string="Parent Reference", required=True, ondelete='cascade')

    # Data fields
    product_name = fields.Char(string="Product Name", required=True)
    quantity = fields.Integer(string="Quantity", default=1)
    price = fields.Float(string="Price", default=0.0)
    
    # Calculated field of the row sum (taking into account the parent discount)
    subtotal = fields.Float(string="Subtotal", compute="_compute_subtotal", store=True)

    @api.depends('quantity', 'price', 'test_id.discount')
    def _compute_subtotal(self):
        for line in self:
            # We take the discount from the parent. If there is no parent, the discount is 0.
            disc = line.test_id.discount if line.test_id else 0.0
            # Formula: Quantity * Price * (1 - % discount)
            line.subtotal = line.quantity * line.price * (1 - disc / 100)

    # Task 5: Validation for negative numbers
    @api.constrains('quantity', 'price')
    def _check_negatives(self):
        for line in self:
            if line.quantity < 0 or line.price < 0:
                raise models.ValidationError("Quantity and Price cannot be negative!")