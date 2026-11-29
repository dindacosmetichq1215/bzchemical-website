<?php
/**
 * BZ Chemical: Online Enquiry form handler.
 * Receives the form on online-enquiry.html and e-mails it to the company.
 * Works on any PHP host (including WordPress hosting) with mail() enabled.
 */

// ---- Settings -------------------------------------------------------------
$RECIPIENT  = 'info@bzchemical.com';        // where enquiries are sent
$SITE_NAME  = 'BZ Chemical';
$FROM_EMAIL = 'noreply@bzchemical.com';      // must be an address on this domain for best delivery
$THANK_YOU  = 'thank-you.html';
$FORM_PAGE  = 'online-enquiry.html';
$MIN_SECONDS = 3;                            // submissions faster than this are treated as bots
// ---------------------------------------------------------------------------

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    header('Location: ' . $FORM_PAGE, true, 303);
    exit;
}

function bz_fail($page) {
    header('Location: ' . $page . '?error=1', true, 303);
    exit;
}
function bz_clean($v, $max = 200) {
    $v = is_string($v) ? trim($v) : '';
    $v = str_replace(array("\r", "\n", "%0a", "%0d"), ' ', $v);   // no header injection
    return mb_substr(strip_tags($v), 0, $max);
}

// Anti-spam: honeypot must be empty, and the form must not be submitted instantly.
if (!empty($_POST['website'])) {
    header('Location: ' . $THANK_YOU, true, 303);   // pretend success to bots
    exit;
}
$ts = isset($_POST['ts']) ? (int) $_POST['ts'] : 0;
if ($ts > 0 && (time() - $ts) < $MIN_SECONDS) {
    header('Location: ' . $THANK_YOU, true, 303);
    exit;
}

$name    = bz_clean($_POST['name'] ?? '');
$email   = bz_clean($_POST['email'] ?? '');
$phone   = bz_clean($_POST['phone'] ?? '', 50);
$subject = bz_clean($_POST['subject'] ?? '');
$message = isset($_POST['message']) ? mb_substr(trim(strip_tags($_POST['message'])), 0, 5000) : '';
$copy    = !empty($_POST['copy']);

$allowed = array('Request Catalogue', 'Request Quotation', 'Specification');
$types = array();
if (!empty($_POST['type']) && is_array($_POST['type'])) {
    foreach ($_POST['type'] as $t) {
        if (in_array($t, $allowed, true)) { $types[] = $t; }
    }
}

if ($name === '' || $phone === '' || $subject === '' || $message === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    bz_fail($FORM_PAGE);
}

$body  = "New enquiry from the {$SITE_NAME} website\n";
$body .= str_repeat('-', 48) . "\n";
$body .= "Name:            {$name}\n";
$body .= "E-mail:          {$email}\n";
$body .= "Contact No:      {$phone}\n";
$body .= "Enquiry type:    " . ($types ? implode(', ', $types) : '-') . "\n";
$body .= "Subject:         {$subject}\n";
$body .= str_repeat('-', 48) . "\n\n";
$body .= $message . "\n\n";
$body .= str_repeat('-', 48) . "\n";
$body .= 'Sent: ' . date('Y-m-d H:i') . ' | IP: ' . ($_SERVER['REMOTE_ADDR'] ?? '') . "\n";

$encSubject = '=?UTF-8?B?' . base64_encode("Website Enquiry: {$subject}") . '?=';
$headers  = "From: {$SITE_NAME} Website <{$FROM_EMAIL}>\r\n";
$headers .= "Reply-To: {$name} <{$email}>\r\n";
$headers .= "MIME-Version: 1.0\r\n";
$headers .= "Content-Type: text/plain; charset=UTF-8\r\n";

$sent = @mail($RECIPIENT, $encSubject, $body, $headers, '-f' . $FROM_EMAIL);

if ($sent && $copy) {
    $copyBody  = "Dear {$name},\n\nThis is a copy of the enquiry you sent to {$SITE_NAME}.\n\n" . $body;
    $copySubject = '=?UTF-8?B?' . base64_encode("Copy of your enquiry: {$subject}") . '?=';
    $copyHeaders  = "From: {$SITE_NAME} <{$FROM_EMAIL}>\r\n";
    $copyHeaders .= "Reply-To: {$SITE_NAME} <{$RECIPIENT}>\r\n";
    $copyHeaders .= "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\n";
    @mail($email, $copySubject, $copyBody, $copyHeaders, '-f' . $FROM_EMAIL);
}

if ($sent) {
    header('Location: ' . $THANK_YOU, true, 303);
} else {
    bz_fail($FORM_PAGE);
}
exit;
