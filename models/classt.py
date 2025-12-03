from odoo import models, fields

class Class(models.Model):
    _name = 'university.class'
    _description = 'Class'

    course_id = fields.Many2one('university.course', string="Course", required=True)
    semester_id = fields.Many2one('university.semester', string="Semester", required=True)

    class_code = fields.Char(string="Class Code")
    capacity = fields.Integer(string="Capacity")
    schedule = fields.Char(string="Schedule")

    enrollment_ids = fields.One2many('university.enrollment', 'class_id', string="Enrollments")
