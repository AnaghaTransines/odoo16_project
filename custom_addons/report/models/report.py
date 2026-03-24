from odoo import models,fields


class ReportWizard(models.Model):
    _name="report.wizard"
    _description="Report wizard"
    
    date=fields.Date(string="Date",required=True)
    ref_num=fields.Char(string="Ref.no",readonly=True,default='New',copy=False)
    party_name=fields.Char(string="Party Name")
    category_name=fields.Char(string="Category Name")
    type=fields.Char(string="type")
    due_date=fields.Date(string="Due Date")    
    status=fields.Selection(selection=[('paid','Paid'),('unpaid','Unpaid')],string="Status")
    total=fields.Float(string="Total")
    payment_type=fields.Char(string="Payment Type")
    recieved_paid=fields.Float(string="Recieved/Paid")
    balance=fields.Float(string="Balance")
    
    