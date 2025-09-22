from odoo import http
from odoo.http import request


class WebsiteBehaviorController(http.Controller):

    @http.route('/website/track_event', type='json', auth='public', methods=['POST'])
    def track_event(self, action_type, product_id=None, sale_order_id=None, page_url=None, extra_info=None):
        """ Track customer behavior from the website """
        visitor_model = request.env['website.visitor'].sudo()
        track_model = request.env['website.track'].sudo()

        # Get or create the visitor
        visitor = visitor_model._get_visitor()
        
        # Create a tracking record
        track_model.create({
            'visitor_id': visitor.id,
            'action_type': action_type,
            'product_id': product_id,
            'sale_order_id': sale_order_id,
            'url': page_url,
            'extra_info': extra_info,
        })
        return {'status': 'ok'}
