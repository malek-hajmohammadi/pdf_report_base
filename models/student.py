from odoo import models, fields,api
from jdatetime import datetime

class Student(models.Model):
    _name = 'school.student'
    _description = 'Student'

    student_number = fields.Char(string="شماره دانشجویی", required=True)
    first_name = fields.Char(string="نام", required=True)
    last_name = fields.Char(string="نام خانوادگی", required=True)

    birth_date= fields.Date(string="تاریخ تولد")

    mobile = fields.Char(string="Mobile")
    email = fields.Char(string="Email")

    entry_year = fields.Integer(string="سال ورود")

    course_ids = fields.One2many('school.course','student_id', string="دروس")



    def get_birth_date_jalali(self):
        if self.birth_date:
            gregorian_date = self.birth_date
            jalali_date = datetime.fromgregorian(day=gregorian_date.day, month=gregorian_date.month,
                                                 year=gregorian_date.year)
            jalali_date = jalali_date.strftime('%Y/%m/%d')
            return jalali_date
        return ''



