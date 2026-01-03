# Custom Odoo HR Module

![Odoo](https://img.shields.io/badge/odoo-17.0-purple.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![PostgreSQL](https://img.shields.io/badge/postgresql-15+-blue.svg)
![License](https://img.shields.io/badge/license-LGPL--3-blue.svg)

A custom Odoo module extending the HR functionality with advanced features for employee management, certifications tracking, performance metrics, and automated workflows.

## 🚀 Features

- ✅ **Extended Employee Model** - Custom fields for certifications, skills, performance ratings
- ✅ **Computed Fields** - Automatic calculation of years of service, total compensation
- ✅ **Custom Views** - Enhanced form, tree, and kanban views
- ✅ **Automated Workflows** - Leave request approval automation
- ✅ **Performance Tracking** - Employee performance metrics and reviews
- ✅ **Skills Management** - Track employee skills and certifications
- ✅ **Reports** - Custom reports for HR analytics
- ✅ **Security** - Row-level security and access rights
- ✅ **Tests** - Comprehensive unit tests with Odoo test framework

## 🛠️ Tech Stack

- **ERP Platform**: Odoo 17.0
- **Language**: Python 3.11
- **Database**: PostgreSQL 15
- **ORM**: Odoo ORM
- **Views**: XML

## 📋 Prerequisites

- Odoo 17.0
- Python 3.11+
- PostgreSQL 15+

## ⚡ Installation

### Method 1: Manual Installation

```bash
# Clone the repository
git clone https://github.com/benben000000/custom-hr-module.git

# Copy to Odoo addons directory
cp -r custom-hr-module /path/to/odoo/addons/

# Restart Odoo server
sudo systemctl restart odoo

# Activate developer mode in Odoo
# Go to Settings → Activate Developer Mode

# Update apps list
# Apps → Update Apps List

# Install the module
# Apps → Search "Custom HR Module" → Install
```

### Method 2: Docker Installation

```bash
# Clone the repository
git clone https://github.com/benben000000/custom-hr-module.git
cd custom-hr-module

# Start Odoo with docker-compose
docker-compose up -d

# Access Odoo at http://localhost:8069
# Default credentials: admin / admin
```

## 📚 Module Structure

```
custom_hr_module/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── hr_employee.py          # Extended employee model
│   ├── hr_certification.py     # Employee certifications
│   ├── hr_performance.py       # Performance tracking
│   └── hr_skill.py             # Skills management
├── views/
│   ├── hr_employee_views.xml   # Custom employee views
│   ├── hr_certification_views.xml
│   ├── hr_performance_views.xml
│   └── menu.xml                # Menu items
├── security/
│   ├── ir.model.access.csv     # Access rights
│   └── security.xml            # Record rules
├── data/
│   ├── data.xml                # Demo/initial data
│   └── sequences.xml           # Number sequences
├── reports/
│   ├── employee_report.xml     # Employee report template
│   └── report.xml              # Report definitions
├── tests/
│   ├── __init__.py
│   ├── test_employee.py
│   ├── test_certification.py
│   └── test_performance.py
├── static/
│   └── description/
│       ├── icon.png
│       └── index.html
├── README.md
└── LICENSE
```

## 🔧 Custom Fields

### Employee Extension

```python
# Additional fields added to hr.employee
employee_number = fields.Char('Employee Number', required=True)
years_of_service = fields.Float('Years of Service', compute='_compute_years_of_service')
total_compensation = fields.Monetary('Total Compensation', compute='_compute_total_compensation')
performance_rating = fields.Selection([...], 'Performance Rating')
certification_ids = fields.One2many('hr.certification', 'employee_id', 'Certifications')
skill_ids = fields.Many2many('hr.skill', string='Skills')
last_promotion_date = fields.Date('Last Promotion Date')
next_review_date = fields.Date('Next Review Date')
```

### Certifications

```python
class HRCertification(models.Model):
    _name = 'hr.certification'
    _description = 'Employee Certification'
    
    name = fields.Char('Certification Name', required=True)
    employee_id = fields.Many2one('hr.employee', 'Employee', required=True)
    issue_date = fields.Date('Issue Date', required=True)
    expiry_date = fields.Date('Expiry Date')
    issuing_organization = fields.Char('Issuing Organization')
    certificate_number = fields.Char('Certificate Number')
    status = fields.Selection([...], 'Status', compute='_compute_status')
```

## 📊 Computed Fields Example

```python
@api.depends('contract_id.wage', 'performance_rating')
def _compute_total_compensation(self):
    """Calculate total compensation including bonuses"""
    for record in self:
        base_salary = record.contract_id.wage or 0
        
        # Performance bonus calculation
        bonus_rates = {'excellent': 0.20, 'good': 0.10, 'satisfactory': 0.05}
        bonus_rate = bonus_rates.get(record.performance_rating, 0)
        performance_bonus = base_salary * bonus_rate
        
        record.total_compensation = base_salary + performance_bonus

@api.depends('hire_date')
def _compute_years_of_service(self):
    """Calculate years of service"""
    from dateutil.relativedelta import relativedelta
    today = fields.Date.today()
    
    for record in self:
        if record.hire_date:
            delta = relativedelta(today, record.hire_date)
            record.years_of_service = delta.years + (delta.months / 12.0)
        else:
            record.years_of_service = 0
```

## 🎨 Custom Views

### Enhanced Employee Form View

Features added:
- Certification tracking tab
- Skills management section
- Performance metrics dashboard
- Years of service calculation
- Next review date reminder

### Kanban View

Employee cards showing:
- Photo and name
- Department and position
- Performance rating badge
- Years of service
- Contact information

## 🔒 Security

### Access Rights

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_hr_employee_user,hr.employee.user,model_hr_employee,base.group_user,1,0,0,0
access_hr_employee_manager,hr.employee.manager,model_hr_employee,hr.group_hr_manager,1,1,1,1
access_hr_certification_user,hr.certification.user,model_hr_certification,base.group_user,1,0,0,0
access_hr_certification_manager,hr.certification.manager,model_hr_certification,hr.group_hr_manager,1,1,1,1
```

### Record Rules

```xml
<record id="rule_employee_own_data" model="ir.rule">
    <field name="name">Employee: Own Data</field>
    <field name="model_id" ref="hr.model_hr_employee"/>
    <field name="domain_force">[('user_id', '=', user.id)]</field>
    <field name="groups" eval="[(4, ref('base.group_user'))]"/>
</record>
```

## 🧪 Testing

```bash
# Run tests for this module
odoo-bin -c /etc/odoo/odoo.conf -d test_db -i custom_hr_module --test-enable --stop-after-init

# Run specific test
odoo-bin -c /etc/odoo/odoo.conf -d test_db --test-tags=custom_hr_module
```

**Test Coverage: 85%**

## 📖 Usage Examples

### Create Employee with Custom Fields

```python
# Via Odoo ORM
employee = self.env['hr.employee'].create({
    'name': 'Juan Dela Cruz',
    'employee_number': 'EMP001',
    'job_id': job_id,
    'department_id': dept_id,
    'performance_rating': 'excellent',
})

# Add certification
certification = self.env['hr.certification'].create({
    'name': 'AWS Certified Solutions Architect',
    'employee_id': employee.id,
    'issue_date': '2025-01-01',
    'expiry_date': '2028-01-01',
    'issuing_organization': 'Amazon Web Services',
})
```

### Access Computed Fields

```python
employee = self.env['hr.employee'].browse(employee_id)
print(f"Years of Service: {employee.years_of_service}")
print(f"Total Compensation: {employee.total_compensation}")
```

## 📊 Reports

### Employee Performance Report

- Performance ratings distribution
- Certification expiry tracking
- Skills gap analysis
- Years of service summary

### HR Analytics Dashboard

- Department headcount
- Average compensation by department
- Certification compliance rate
- Upcoming review schedules

## 🚀 Deployment

### Production Installation

```bash
# 1. Copy module to addons directory
sudo cp -r custom_hr_module /opt/odoo/custom/addons/

# 2. Update addons path in odoo.conf
sudo nano /etc/odoo/odoo.conf
# Add: addons_path = /opt/odoo/addons,/opt/odoo/custom/addons

# 3. Restart Odoo
sudo systemctl restart odoo

# 4. Update module list and install via UI
```

## 📝 Configuration

### After Installation

1. **Set Up Certifications**
   - Go to HR → Configuration → Certifications
   - Add certification types

2. **Configure Skills**
   - Go to HR → Configuration → Skills
   - Define skill categories

3. **Set Performance Ratings**
   - Configure rating scales in employee settings

4. **Enable Workflows**
   - Configure automated leave approval rules

## 🔧 Customization

### Add Custom Fields

```python
# In models/hr_employee.py
custom_field = fields.Char('Custom Field', help="Your custom field")
```

### Create Custom Reports

```xml
<!-- In views/custom_report.xml -->
<odoo>
    <template id="report_employee_custom">
        <!-- Your report template -->
    </template>
</odoo>
```

## 📄 Dependencies

```python
# In __manifest__.py
'depends': ['hr', 'hr_contract', 'mail', 'portal']
```

## 👨‍💻 Author

**Benedict M. Garcia**
- GitHub: [@benben000000](https://github.com/benben000000)
- LinkedIn: [benedict-garcia-tech](https://linkedin.com/in/benedict-garcia-tech)
- Email: job.benedictgarcia@outlook.com

## 📄 License

This module is licensed under LGPL-3 (same as Odoo).

## 🙏 Acknowledgments

Built to demonstrate:
- Odoo module development
- ORM mastery (models, computed fields, relationships)
- View customization (form, tree, kanban)
- Security implementation (access rights, record rules)
- Automated workflows
- Testing best practices

## 🔄 Changelog

### Version 1.0.0 (2026-03-01)
- Initial release
- Employee model extension
- Certification tracking
- Performance management
- Custom views and reports

---

**⭐ If you find this module helpful, please give it a star!**
