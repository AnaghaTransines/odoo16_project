from odoo import models,fields
from odoo.exceptions import ValidationError
import io
import json
from datetime import datetime, date
from dateutil.rrule import rrule, DAILY
from odoo import fields, models
from odoo.exceptions import ValidationError
from odoo.tools import date_utils, json_default
try:
    from odoo.tools.misc import xlsxwriter
except ImportError:
    import xlsxwriter
    
    
class PdfReportWizard(models.TransientModel):
    _name="pdfreport.wizard"
    _description="Pdf Report Wizard"
    
    from_date=fields.Date(string="From date")
    to_date=fields.Date(string="To date")
    
    
    def action_print_report(self):
        print("nm")
    
    

    
    
    
    
    