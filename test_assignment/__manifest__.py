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
        'views/split_wizard_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'test_assignment/static/src/scss/custom_styles.scss',
            'test_assignment/static/src/js/single_line_widget.js',
            'test_assignment/static/src/js/systray_date.js',
            'test_assignment/static/src/xml/systray_date.xml',
            'test_assignment/static/src/xml/activity_popover_inherit.xml',

        ]
    },
    'installable': True,
    'application': True,
}