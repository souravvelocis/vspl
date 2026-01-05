frappe.ready(function () {

    // Only run for Administrator user
    if (frappe.session.user === "Administrator") {

        console.log("Admin Custom Desk UI Loaded!");

        // Example: Change background color of desk
        document.body.style.backgroundColor = "#f4f7ff";

        // Example: Change Sidebar Text
        let el = document.querySelector(".sidebar-section .module-title");
        if (el) el.innerHTML = "Admin Panel";

        // Example: Add Custom Message
        frappe.msgprint("Welcome Admin!");
    }
});
