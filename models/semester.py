from odoo import models, fields

class Semester(models.Model):
    _name = 'school.semester'
    _description = 'Semester'

    name = fields.Char(string="Semester Name", required=True)
    year = fields.Integer(string="Year")
    term = fields.Selection([
        ('spring', "Spring"),
        ('summer', "Summer"),
        ('fall', "Fall"),
    ], string="Term")

    class_ids = fields.One2many('school.class', 'semester_id', string="Classes")
