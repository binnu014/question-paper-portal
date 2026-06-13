/**
 * Previous Year Question Paper Portal (script.js)
 * -----------------------------------------------
 * This file adds client-side polish, dynamic search filtering as you type,
 * upload form checks, and file selection feedback.
 */

document.addEventListener('DOMContentLoaded', function () {
    console.log("SIST PYQ Portal JS Loaded Successfully.");

    // --- 1. Dynamic File Input Upload Status Indicator ---
    const fileInputField = document.getElementById('file');
    const uploadStatusLabel = document.getElementById('upload-status-text');

    if (fileInputField && uploadStatusLabel) {
        fileInputField.addEventListener('change', function (e) {
            if (e.target.files && e.target.files.length > 0) {
                const selectedFile = e.target.files[0];
                const fileSizeMB = (selectedFile.size / (1024 * 1024)).toFixed(2);
                
                // Show selected file name and its size
                uploadStatusLabel.innerHTML = `
                    <span class="text-success d-block">
                        <i class="bi bi-check-circle-fill me-1"></i> Ready: ${selectedFile.name}
                    </span>
                    <span class="text-muted text-[11px] d-block mt-1">Size: ${fileSizeMB} MB</span>
                `;
            } else {
                uploadStatusLabel.textContent = "Click below to locate exam paper document";
            }
        });
    }

    // --- 2. Real-Time Search Filtering on /papers Page ---
    const searchSubjectField = document.getElementById('search');
    const semesterSelector = document.getElementById('semester');
    const yearSelector = document.getElementById('year');
    const papersTableRows = document.querySelectorAll('tbody tr');

    if (searchSubjectField || semesterSelector || yearSelector) {
        // Function to filter table rows dynamically in the browser
        const performClientSideFilter = () => {
            const searchQueryValue = (searchSubjectField ? searchSubjectField.value : '').toLowerCase().trim();
            const semesterValue = semesterSelector ? semesterSelector.value : '';
            const yearValue = yearSelector ? yearSelector.value : '';

            let matchesCount = 0;

            papersTableRows.forEach(row => {
                // If it's the "No papers found" row, skip
                if (row.querySelector('td[colspan]')) return;

                const subjectText = row.querySelector('td:nth-child(2) .fw-bold').textContent.toLowerCase();
                const semesterText = row.querySelector('td:nth-child(3) .badge').textContent.replace('Semester', '').trim();
                const yearText = row.querySelector('td:nth-child(4)').textContent.trim();

                const matchesQuery = subjectText.includes(searchQueryValue);
                const matchesSemester = semesterValue === '' || semesterText === semesterValue;
                const matchesYear = yearValue === '' || yearText === yearValue;

                if (matchesQuery && matchesSemester && matchesYear) {
                    row.style.display = '';
                    matchesCount++;
                } else {
                    row.style.top = '0';
                    row.style.display = 'none';
                }
            });

            // Update UI filter item count in table row dynamically if a counter badge is available
            console.log(`Matching papers filter count: ${matchesCount}`);
        };

        // Attach event listeners for typing or clicking indicators
        if (searchSubjectField) {
            searchSubjectField.addEventListener('input', performClientSideFilter);
        }
        if (semesterSelector) {
            semesterSelector.addEventListener('change', performClientSideFilter);
        }
        if (yearSelector) {
            yearSelector.addEventListener('change', performClientSideFilter);
        }
    }

    // --- 3. Auto-Dismiss Flash Alerts after 5 seconds ---
    const flashAlerts = document.querySelectorAll('.alert');
    flashAlerts.forEach(alert => {
        setTimeout(() => {
            // Check if BS dismiss element exists and invoke click
            const closeBtn = alert.querySelector('.btn-close');
            if (closeBtn) {
                closeBtn.click();
            }
        }, 5000);
    });
});
