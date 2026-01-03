# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import timedelta


class HRCertification(models.Model):
    _name = 'hr.certification'
    _description = 'Employee Certification'
    _order = 'issue_date desc'
    
    name = fields.Char('Certification Name', required=True)
    employee_id = fields.Many2one('hr.employee', 'Employee', required=True, ondelete='cascade')
    issue_date = fields.Date('Issue Date', required=True, default=fields.Date.today)
    expiry_date = fields.Date('Expiry Date')
    issuing_organization = fields.Char('Issuing Organization')
    certificate_number = fields.Char('Certificate Number')
    status = fields.Selection([
        ('active', 'Active'),
        ('expired', 'Expired'),
        ('expiring_soon', 'Expiring Soon')
    ], string='Status', compute='_compute_status', store=True)
    days_until_expiry = fields.Integer('Days Until Expiry', compute='_compute_status')
    notes = fields.Text('Notes')
    
    @api.depends('expiry_date')
    def _compute_status(self):
        today = fields.Date.today()
        for cert in self:
            if not cert.expiry_date:
                cert.status = 'active'
                cert.days_until_expiry = 0
            else:
                cert.days_until_expiry = (cert.expiry_date - today).days
                if cert.expiry_date < today:
                    cert.status = 'expired'
                elif cert.days_until_expiry <= 30:
                    cert.status = 'expiring_soon'
                else:
                    cert.status = 'active'
    
    def name_get(self):
        """Custom display name"""
        result = []
        for cert in self:
            name = f"{cert.name} - {cert.employee_id.name}"
            result.append((cert.id, name))
        return result
