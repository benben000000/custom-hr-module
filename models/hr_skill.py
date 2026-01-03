# -*- coding: utf-8 -*-

from odoo import models, fields


class HRSkill(models.Model):
    _name = 'hr.skill'
    _description = 'Employee Skill'
    
    name = fields.Char('Skill Name', required=True)
    category = fields.Selection([
        ('technical', 'Technical'),
        ('soft', 'Soft Skills'),
        ('language', 'Language'),
        ('certification', 'Certification')
    ], string='Category', required=True)
    description = fields.Text('Description')
    
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Skill name must be unique!')
    ]
