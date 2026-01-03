# -*- coding: utf-8 -*-

from odoo import models, fields, api


class HRPerformance(models.Model):
    _name = 'hr.performance'
    _description = 'Performance Review'
    _order = 'review_date desc'
    
    name = fields.Char('Review Title', required=True)
    employee_id = fields.Many2one('hr.employee', 'Employee', required=True, ondelete='cascade')
    reviewer_id = fields.Many2one('hr.employee', 'Reviewer', required=True)
    review_date = fields.Date('Review Date', required=True, default=fields.Date.today)
    period_start = fields.Date('Period Start')
    period_end = fields.Date('Period End')
    
    # Ratings
    goals_achievement = fields.Integer('Goals Achievement (%)', default=0)
    quality_of_work = fields.Selection([
        ('1', 'Poor'),
        ('2', 'Fair'),
        ('3', 'Good'),
        ('4', 'Excellent'),
        ('5', 'Outstanding')
    ], string='Quality of Work')
    communication = fields.Selection([
        ('1', 'Poor'),
        ('2', 'Fair'),
        ('3', 'Good'),
        ('4', 'Excellent'),
        ('5', 'Outstanding')
    ], string='Communication')
    teamwork = fields.Selection([
        ('1', 'Poor'),
        ('2', 'Fair'),
        ('3', 'Good'),
        ('4', 'Excellent'),
        ('5', 'Outstanding')
    ], string='Teamwork')
    
    # Comments
    strengths = fields.Text('Strengths')
    areas_for_improvement = fields.Text('Areas for Improvement')
    goals_next_period = fields.Text('Goals for Next Period')
    overall_comments = fields.Text('Overall Comments')
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('acknowledged', 'Acknowledged by Employee')
    ], string='Status', default='draft')
    
    def action_submit(self):
        """Submit review"""
        self.state = 'submitted'
    
    def action_acknowledge(self):
        """Employee acknowledges review"""
        self.state = 'acknowledged'
