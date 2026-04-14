{
    'name': 'To-Do Application', 
    'description': 'Manage your personal tasks in this module', 
    'author': 'Dnl', 
    'depends': ['mail'],
    'data': [
        'security/ir.model.access.csv',
        'security/todo_access_rules.xml',
        'views/todo_view.xml',
    ],
    'application': True,
    'istallable': True,

}