/** @odoo-module **/

import { Component, onMounted, onWillUnmount } from "@odoo/owl";
import { ajax } from "@web/core/ajax";
import { registry } from "@web/core/registry";

export class CustomerBehaviorTracker extends Component {
    setup() {
        this._observer = null;

        onMounted(() => {
            // Track page visit on load
            this.trackEvent("visit", null, null, window.location.href);

            // Track product clicks
            document.querySelectorAll("[data-product-click]").forEach((el) => {
                el.addEventListener("click", (ev) => {
                    const productId = el.dataset.productClick;
                    this.trackEvent("click", productId, null, window.location.href);
                });
            });

            // Track add-to-cart clicks
            document.querySelectorAll("[data-add-to-cart]").forEach((el) => {
                el.addEventListener("click", (ev) => {
                    const productId = el.dataset.addToCart;
                    this.trackEvent("add_to_cart", productId, null, window.location.href);
                });
            });

            // Track purchases on order confirmation page
            const orderElem = document.querySelector("#order-confirmation[data-order-id]");
            if (orderElem) {
                const orderId = orderElem.dataset.orderId;
                this.trackEvent("purchase", null, orderId, window.location.href);
            }
        });

        onWillUnmount(() => {
            // Clean up listeners if needed
        });
    }

    async trackEvent(actionType, productId = null, saleOrderId = null, pageUrl = null) {
        try {
            await ajax.jsonRpc("/website/track_event", "call", {
                action_type: actionType,
                product_id: productId,
                sale_order_id: saleOrderId,
                page_url: pageUrl,
            });
        } catch (e) {
            console.error("Tracking failed", e);
        }
    }
}

CustomerBehaviorTracker.template = "ecommerce_insights.CustomerBehaviorTracker";

// Auto-mount on all pages (or specify a container selector)
registry.category("public_components").add("customer_behavior_tracker", {
    component: CustomerBehaviorTracker,
    selector: "body",
});
