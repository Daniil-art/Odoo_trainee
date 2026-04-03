/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";

export class SystrayDate extends Component {
    // Specify the name of the XML template
    static template = "test_assignment.SystrayDate";

    // Method for obtaining the current date
    get currentDate() {
        const today = new Date();
        return today.toLocaleDateString();
    }

    // Click event (Open link)
    onClick() {
        window.open("https://github.com/odoo/odoo", "_blank");
    }
}

// Register in the ‘systray’ category (top panel)
// sequence: 10 determines where the icon will appear (to the left or to the right)
registry.category("systray").add("test_assignment.SystrayDate", {
    Component: SystrayDate,
}, { sequence: 15 });