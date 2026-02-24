{
    'name': 'Test Assignment L1',
    'version': '1.0',
    'category': 'Education',
    'depends': ['base', 'contacts', 'sale_management', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/test_model_views.xml',
        'views/partner_wizard_views.xml',
        'views/res_partner_views.xml',
        'views/sale_order_views.xml',
        'reports/custom_invoice_report.xml',
        'reports/sale_report_inherit.xml',
    ],
    'installable': True,
    'application': True,
}