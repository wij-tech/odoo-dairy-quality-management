# from odoo import http


# class CclLait(http.Controller):
#     @http.route('/ccl_lait/ccl_lait', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ccl_lait/ccl_lait/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ccl_lait.listing', {
#             'root': '/ccl_lait/ccl_lait',
#             'objects': http.request.env['ccl_lait.ccl_lait'].search([]),
#         })

#     @http.route('/ccl_lait/ccl_lait/objects/<model("ccl_lait.ccl_lait"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ccl_lait.object', {
#             'object': obj
#         })

