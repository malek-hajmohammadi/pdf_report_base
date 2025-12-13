from odoo import models, fields

class Semester(models.Model):
    _name = 'school.semester'
    _description = 'Semester'

    name = fields.Char(string="Semester Name", required=True)
    year = fields.Integer(string="Year")
    term = fields.Selection([
        ('first', "اول"),
        ('second', "دوم"),
        ('summer', "تابستان"),
    ], string="first")

    # class_ids = fields.One2many('school.classt', 'semester_id', string="Classes")
