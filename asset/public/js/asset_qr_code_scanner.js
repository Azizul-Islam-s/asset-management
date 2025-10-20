frappe.ui.form.on('Asset Repair', {
    refresh: function(frm) {
        console.log("calling from hooks..........");
        // Ensure the button is added only once
        if (!frm.fields_dict.asset.$wrapper.find('.scan-btn').length) {
            // Create the Scan button with blue color
            let scan_button = $('<button type="button" class="btn btn-primary btn-xs scan-btn" style="margin-left: 5px;">Scan</button>')
                .click(function() {
                    start_qr_scanner(frm);
                });

            // Find the input element of the Asset field
            let asset_input = frm.fields_dict.asset.$wrapper.find('input');

            // Wrap the input and button in a container to align them
            let input_wrapper = $('<div class="qr-input-wrapper" style="display: flex; align-items: center;"></div>');

            // Move the input into the wrapper
            asset_input.detach().appendTo(input_wrapper);

            // Append the button to the wrapper
            input_wrapper.append(scan_button);

            // Replace the original input with the new wrapper
            frm.fields_dict.asset.$wrapper.find('.control-input').html(input_wrapper);
        }
    }
});


function start_qr_scanner(frm) {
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
            { facingMode: "environment" },
            {
                fps: 10,
                qrbox: 250
            },
            (decodedText, decodedResult) => {
                console.log('QR code scanned:', decodedText);
                frm.set_value('asset', decodedText);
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

