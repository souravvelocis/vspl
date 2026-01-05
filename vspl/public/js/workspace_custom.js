frappe.provide("frappe.workspace");

frappe.workspace.Workspace = class Workspace extends frappe.workspace.Workspace {
    async setup() {
        await super.setup();

        // Different template for different users
        const user = frappe.session.user;

        if (user === "manager@example.com") {
            this.make_manager_template();
        } else {
            this.make_default_template();
        }
    }

    make_default_template() {
        this.$wrapper.html(`
            <div class="mydesk-wrapper">
                <div class="mydesk-header">
                    <h2>Welcome Back</h2>
                </div>

                <div class="mydesk-content">
                    ${this.render_blocks()}
                </div>
            </div>
        `);
    }

    make_manager_template() {
        this.$wrapper.html(`
            <div class="manager-desk">
                <div class="manager-banner">
                    <h1>Manager Dashboard</h1>
                </div>

                <div class="manager-content">
                    ${this.render_blocks()}
                </div>
            </div>
        `);
    }
};
