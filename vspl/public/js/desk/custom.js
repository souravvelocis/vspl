// $(document).ready(function() {
//     // Check every 500ms if the navbar is rendered
//     let checkNavbar = setInterval(function() {
//         if ($('.navbar .container').length) {
//             clearInterval(checkNavbar);
//             addRoleToNavbar();
//         }
//     }, 500);

//     function addRoleToNavbar() {
//         // Only run if not already added
//         if ($('.user-role-badge').length === 0) {
//             let roles = frappe.user_roles;
//             let targetRoles = ["Instructor", "Location Head", "Student"];
//             let displayRole = roles.find(role => targetRoles.includes(role));

//             if (displayRole) {
//                 // We inject it specifically before the notification icon
//                 $('.navbar .container .flex-fill').after(`
//                     <div class="user-role-badge" style="
//                         background-color: #2c3e50;
//                         color: white;
//                         padding: 2px 12px;
//                         border-radius: 20px;
//                         font-size: 11px;
//                         margin-right: 10px;
//                         align-self: center;
//                     ">
//                         ${displayRole}
//                     </div>
//                 `);
//             }
//         }
//     }
// });

// This runs only in Desk, after frappe is fully loaded

$(document).on('app_ready toolbar_setup', function() {
    // Prevent adding multiple times (e.g., on page change)
    if ($('.custom-navbar-role').length) return;

    const roles = frappe.user_roles || [];
    const role_text = roles.length ? roles.join(', ') : 'No Roles';

    const role_element = $(`
        <div class="custom-navbar-role text-muted small ellipsis" style="margin-right: 20px; max-width: 250px; line-height: 50px;">
            <i class="fa fa-user-tag"></i> ${role_text}
        </div>
    `);

    // Insert before the user dropdown/avatar
    const user_dropdown = $('.navbar .dropdown-navbar-user, .navbar .navbar-right .dropdown');
    if (user_dropdown.length) {
        role_element.insertBefore(user_dropdown.first());
    } else {
        // Fallback
        $('.navbar-right').prepend(role_element);
    }
});