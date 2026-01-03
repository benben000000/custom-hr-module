# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime
from dateutil.relativedelta import relativedelta


class HREmployee(models.Model):
    _inherit = 'hr.employee'
    
    # Extended fields
    employee_number = fields.Char('Employee Number', required=True, copy=False)
    years_of_service = fields.Float('Years of Service', compute='_compute_years_of_service', store=True)
    total_compensation = fields.Monetary('Total Compensation', compute='_compute_total_compensation', currency_field='currency_id')
    performance_rating = fields.Selection([
        ('needs_improvement', 'Needs Improvement'),
        ('meets_expectations', 'Meets Expectations'),
        ('exceeds_expectations', 'Exceeds Expectations'),
        ('outstanding', 'Outstanding')
    ], string='Performance Rating', default='meets_expectations')
    
    # Relationships
    certification_ids = fields.One2many('hr.certification', 'employee_id', string='Certifications')
    performance_review_ids = fields.One2many('hr.performance', 'employee_id', string='Performance Reviews')
    skill_ids = fields.Many2many('hr.skill', string='Skills')
    
    # Dates
    last_promotion_date = fields.Date('Last Promotion Date')
    next_review_date = fields.Date('Next Review Date')
    
    # Counters
    certification_count = fields.Integer('Certifications', compute='_compute_certification_count')
    active_certification_count = fields.Integer('Active Certifications', compute='_compute_certification_count')
    
    @api.depends('certification_ids', 'certification_ids.status')
    def _compute_certification_count(self):
        for employee in self:
            employee.certification_count = len(employee.certification_ids)
            employee.active_certification_count = len(employee.certification_ids.filtered(lambda c: c.status == 'active'))
    
    @api.depends('work_entry_ids.date_start')
    def _compute_years_of_service(self):
        today = fields.Date.today()
        for employee in self:
            if employee.work_entry_ids:
                first_entry = min(employee.work_entry_ids.mapped('date_start'))
                delta = relativedelta(today, first_entry)
                employee.years_of_service = delta.years + (delta.months / 12.0)
            else:
                employee.years_of_service = 0.0
    
    @api.depends('contract_id.wage', 'performance_rating')
    def _compute_total_compensation(self):
        for employee in self:
            base_salary = employee.contract_id.wage if employee.contract_id else 0
            
            # Performance bonus calculation
            bonus_rates = {
                'outstanding': 0.20,
                'exceeds_expectations': 0.10,
                'meets_expectations': 0.05,
                'needs_improvement': 0.00
            }
            bonus_rate = bonus_rates.get(employee.performance_rating, 0)
            performance_bonus = base_salary * bonus_rate
            
            employee.total_compensation = base_salary + performance_bonus
    
    @api.model
    def create(self, vals):
        # Auto-generate employee number if not provided
        if not vals.get('employee_number'):
            vals['employee_number'] = self.env['ir.sequence'].next_by_code('hr.employee.number') or '/'
        return super(HREmployee, self).create(vals)
    
    def action_view_certifications(self):
        """Open certifications listview"""
        self.ensure_one()
        return {
            'name': 'Certifications',
            'type': 'ir.actions.act_window',
            'res_model': 'hr.certification',
            'view_mode': 'tree,form',
            'domain': [('employee_id', '=', self.id)],
            'context': {'default_employee_id': self.id}
        }
    
    def action_schedule_review(self):
        """Schedule next performance review"""
        self.ensure_one()
        # Set next review to 6 months from now
        self.next_review_date = fields.Date.add(fields.Date.today(), months=6)
