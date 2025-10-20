frappe.listview_settings['Asset Repair'] = {
    onload: function(listview) {
        // Ensure the filters are rendered before trying to add the scan button
        frappe.after_ajax(() => {
            add_scan_button_beside_asset_filter(listview);
        });
    }
};

function add_scan_button_beside_asset_filter(listview) {
    // Wait for the filter area to render the input field for the asset filter
    setTimeout(() => {
        let asset_filter_input = $('[data-fieldname="asset"]').find('input');

        // Ensure the button is only added once
        if (asset_filter_input.length && !asset_filter_input.siblings('.scan-btn').length) {
            // Create the Scan button
            let scan_button = $('<button type="button" class="btn btn-primary btn-xs scan-btn" style="margin-left: 5px;margin-top: 5px;">Scan QR Code</button>')
                .click(function() {
                    start_qr_scanner(listview);
                });

            // Append the button next to the asset filter input
            asset_filter_input.after(scan_button);
        }
    }, 500); // Adjust the timeout if needed based on how quickly the filters load
}

function start_qr_scanner(listview) {
    if (typeof Html5Qrcode === 'undefined') {
        frappe.msgprint('QR code scanner library not loaded. Please contact your administrator.');
        console.error('Html5Qrcode is undefined.');
        return;
    }

    // Generate a unique ID for the scanner element to avoid conflicts
    let scannerId = 'qr-code-scanner-' + new Date().getTime();
    let html5QrCode;
    let isScannerRunning = false;

    let d = new frappe.ui.Dialog({
        title: 'Scan QR Code',
        fields: [
            {
                fieldtype: 'HTML',
                fieldname: 'qr_code_scanner',
                options: `<div id="${scannerId}" style="width:100%;"></div>`
            }
        ],
        primary_action_label: 'Close',
        primary_action() {
            stopScanner();
        }
    });

    d.show();

    // Wait for the dialog to render before accessing the element
    setTimeout(() => {
        let qrCodeScannerElement = document.getElementById(scannerId);

        if (!qrCodeScannerElement) {
            frappe.msgprint('Unable to find the QR code scanner element.');
            console.error(`Element with id="${scannerId}" not found.`);
            return;
        }

        // Initialize the Html5Qrcode object
        html5QrCode = new Html5Qrcode(scannerId);

        // Start scanning
        html5QrCode.start(
            { facingMode: "environment" }, // Use the environment-facing camera
            {
                fps: 10, // Frames per second
                qrbox: 250 // QR scanning box size
            },
            (decodedText, decodedResult) => {
                console.log('QR code scanned:', decodedText);

                // Set the scanned value in the asset filter input and trigger change event
                let asset_filter_input = $('[data-fieldname="asset"]').find('input');
                asset_filter_input.val(decodedText).trigger('change'); // Trigger the change event to apply the filter

                stopScanner();
            },
            (errorMessage) => {
                console.log('QR Code scan error:', errorMessage);
            }
        ).then(() => {
            isScannerRunning = true;
            console.log('Scanner started successfully.');
        }).catch(err => {
            console.error('Unable to start scanning.', err);
            frappe.msgprint('Unable to start the QR code scanner. Please check camera permissions.');
            d.hide();
        });
    }, 500);

    function stopScanner() {
        if (html5QrCode && isScannerRunning) {
            html5QrCode.stop().then(() => {
                console.log('Scanner stopped.');
                html5QrCode.clear(); // Clear the canvas and remove video element
                isScannerRunning = false;
                d.hide();
            }).catch(err => {
                console.error('Failed to stop scanning.', err);
                d.hide();
            });
        } else {
            d.hide();
        }
    }

    // Ensure that the scanner is stopped when the dialog is hidden
    d.$wrapper.on('hidden.bs.modal', function () {
        if (html5QrCode && isScannerRunning) {
            html5QrCode.stop().then(() => {
                html5QrCode.clear();
                isScannerRunning = false;
            }).catch(err => {
                console.error('Error stopping scanner on dialog hide:', err);
            });
        }
    });
}
