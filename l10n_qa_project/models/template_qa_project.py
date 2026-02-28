from odoo import models, _
from odoo.addons.account.models.chart_template import template


class AccountChartTemplate(models.AbstractModel):
    _inherit = 'account.chart.template'
    
    @template('qa_project')
    def _get_qa_project_template_data(self):
        return {
            'name': _('Project'),
            'sequence': 0,
            'code_digits': '6',
            'use_anglo_saxon': False,
            'property_account_receivable_id': 'l10n_qa_prj_acc_111101',
            'property_account_payable_id': 'l10n_qa_prj_acc_210101',           
        }
    
    
    @template('qa_project', 'res.company')
    def _get_qa_project_res_company(self):
        return {
            self.env.company.id: {
                'account_fiscal_country_id': 'base.qa',
                'anglo_saxon_accounting': False,
                'bank_account_code_prefix': '1101',
                'cash_account_code_prefix': '1102',
                'transfer_account_code_prefix': '1001',
                'transfer_account_id': 'l10n_qa_prj_acc_100101',
                'account_journal_suspense_account_id': 'l10n_qa_prj_acc_100104',
                'account_journal_early_pay_discount_gain_account_id': 'l10n_qa_prj_acc_410103',
                'account_journal_early_pay_discount_loss_account_id': 'l10n_qa_prj_acc_510106',
                'income_currency_exchange_account_id': 'l10n_qa_prj_acc_411101',
                'expense_currency_exchange_account_id': 'l10n_qa_prj_acc_614103',
                'gain_account_id': 'l10n_qa_prj_acc_411102',
                'loss_account_id': 'l10n_qa_prj_acc_614104',
                'default_cash_difference_income_account_id': 'l10n_qa_prj_acc_411103',
                'default_cash_difference_expense_account_id': 'l10n_qa_prj_acc_614105',
                'deferred_expense_journal_id': 'deferred_exp',
                'deferred_expense_account_id': 'l10n_qa_prj_acc_115103',
                'deferred_revenue_journal_id': 'deferred_rev',
                'deferred_revenue_account_id': 'l10n_qa_prj_acc_212102',
                'downpayment_account_id': 'l10n_qa_prj_acc_212101',
                'income_account_id' : 'l10n_qa_prj_acc_410101',
                'expense_account_id': 'l10n_qa_prj_acc_510101',
                'account_stock_journal_id': 'inventory_valuation',
                'account_stock_valuation_id' : 'l10n_qa_prj_acc_112101',
            },
        }
    
    @template('qa_project', 'account.journal')
    def _get_qa_account_journal(self):
        return {
            "depreciation": {
                'name': 'Depreciation',
                'code': 'DEP',
                'type': 'general',
                'show_on_dashboard': False,
                'sequence': 91,
            },
            "deferred_exp": {
                'name': 'Deferred Expenses',
                'code': 'DEFXP',
                'type': 'general',
                'show_on_dashboard': False,
                'sequence': 92,
            },
            "deferred_rev": {
                'name': 'Deferred Revenues',
                'code': 'DEFRV',
                'type': 'general',
                'show_on_dashboard': False,
                'sequence': 93,
            },
            "salaries": {
                'name': 'Salaries and Wages',
                'code': 'SALW',
                'type': 'general',
                'show_on_dashboard': False,
                'sequence': 94,
            },
            "loans": {
                'name': 'Loans',
                'code': 'LOAN',
                'type': 'general',
                'show_on_dashboard': False,
                'sequence': 95,
            },
            "tax_adjustment": {
                'name': 'Tax Adjustment',
                'code': 'TADJ',
                'type': 'general',
                'show_on_dashboard': False,
                'sequence': 96,
            },
        }