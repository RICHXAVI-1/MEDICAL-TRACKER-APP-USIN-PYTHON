document.addEventListener('DOMContentLoaded', function() {
    // Initialize date pickers on date input fields
    const datePickers = document.querySelectorAll('.date-picker');
    datePickers.forEach(function(input) {
        // Use the input's built-in date picker by setting type to date
        if (input.type !== 'date') {
            input.type = 'date';
        }
    });

    // Initialize time pickers on time input fields
    const timePickers = document.querySelectorAll('.time-picker');
    timePickers.forEach(function(input) {
        // Use the input's built-in time picker by setting type to time
        if (input.type !== 'time') {
            input.type = 'time';
        }
    });

    // Handle confirmation dialogs
    const confirmButtons = document.querySelectorAll('[data-confirm]');
    confirmButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            const message = this.getAttribute('data-confirm');
            if (!confirm(message)) {
                e.preventDefault();
            }
        });
    });

    // Handle appointment status changes
    const statusForms = document.querySelectorAll('.appointment-status-form');
    statusForms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            const status = this.getAttribute('data-status');
            const appointmentId = this.getAttribute('data-appointment-id');
            
            if (status === 'Cancelled') {
                if (!confirm('Are you sure you want to cancel this appointment?')) {
                    e.preventDefault();
                }
            }
        });
    });

    // Patient search functionality
    const patientSearchInput = document.getElementById('patient-search');
    if (patientSearchInput) {
        patientSearchInput.addEventListener('keyup', function() {
            const searchTerm = this.value.toLowerCase();
            const patientRows = document.querySelectorAll('.patient-row');
            
            patientRows.forEach(function(row) {
                const patientName = row.getAttribute('data-name').toLowerCase();
                const patientId = row.getAttribute('data-id').toLowerCase();
                const patientPhone = row.getAttribute('data-phone').toLowerCase();
                
                if (patientName.includes(searchTerm) || 
                    patientId.includes(searchTerm) || 
                    patientPhone.includes(searchTerm)) {
                    row.style.display = '';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    }

    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
    
    // Chart for dashboard (if present)
    const appointmentChartElement = document.getElementById('appointmentChart');
    if (appointmentChartElement) {
        // Get data from element data attributes
        const scheduled = parseInt(appointmentChartElement.getAttribute('data-scheduled') || 0);
        const completed = parseInt(appointmentChartElement.getAttribute('data-completed') || 0);
        const cancelled = parseInt(appointmentChartElement.getAttribute('data-cancelled') || 0);
        
        const ctx = appointmentChartElement.getContext('2d');
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Scheduled', 'Completed', 'Cancelled'],
                datasets: [{
                    data: [scheduled, completed, cancelled],
                    backgroundColor: ['#0d6efd', '#198754', '#dc3545'],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }
    
    // Gender distribution chart for reports
    const genderChartElement = document.getElementById('genderChart');
    if (genderChartElement) {
        // Get data from element data attributes
        const male = parseInt(genderChartElement.getAttribute('data-male') || 0);
        const female = parseInt(genderChartElement.getAttribute('data-female') || 0);
        const other = parseInt(genderChartElement.getAttribute('data-other') || 0);
        
        const ctx = genderChartElement.getContext('2d');
        new Chart(ctx, {
            type: 'pie',
            data: {
                labels: ['Male', 'Female', 'Other'],
                datasets: [{
                    data: [male, female, other],
                    backgroundColor: ['#0d6efd', '#fd7e14', '#6f42c1'],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }
});
