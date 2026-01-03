{
    'name': 'Custom HR Module',
    'version': '1.0.0',
    'category': 'Human Resources',
    'summary': 'Extended HR features with certifications, performance tracking, and skills management',
    'description': """
        Custom HR Module - Enhanced Employee Management
        
        Features:
        - Extended employee model with custom fields
        - Employee certifications tracking with expiry alerts
        - Performance management and reviews
        - Skills and competencies management
        - Custom views (form, tree, kanban)
        - Automated workflows
        - Custom reports and analytics
    """,
    'author': 'Benedict M. Garcia',
    'website': 'https://github.com/benben000000/custom-hr-module',
    'license': 'LGPL-3',
    'depends': ['hr', 'hr_contract', 'mail', 'portal'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequences.xml',
        'views/hr_employee_views.xml',
        'views/hr_certification_views.xml',
        'views/hr_performance_views.xml',
        'views/hr_skill_views.xml',
        'views/menu.xml',
        'reports/employee_report.xml',
    ],
    'demo': [
        'data/demo_data.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
