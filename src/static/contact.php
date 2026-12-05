<?php
/*
 * FieldBridge Analytics contact form handler.
 * Works on any host with PHP 7.4 or newer (cPanel, DirectAdmin, Plesk and most shared hosting).
 *
 * 1. Set TO_EMAIL to the inbox that should receive messages.
 * 2. Set FROM_EMAIL to an address on YOUR domain (for example noreply@fieldbridgeanalytics.com).
 *    Many hosts block mail that claims to come from Gmail, so this must be your own domain.
 * 3. Optional: fill in the ERPNext settings to save each enquiry as a Lead in ERPNext.
 */

const TO_EMAIL   = 'kumahgeorge208@gmail.com';
const FROM_EMAIL = 'noreply@fieldbridgeanalytics.com';
const SITE_NAME  = 'FieldBridge Analytics';

// Optional ERPNext lead capture. Leave ERP_URL empty to switch off.
const ERP_URL    = '';   // e.g. https://fieldbridge-analytics.duckdns.org
const ERP_KEY    = '';   // API key of an ERPNext user with permission to create Leads
const ERP_SECRET = '';   // API secret of that user

// ---------------------------------------------------------------------------

session_start();
$wantsJson = isset($_SERVER['HTTP_ACCEPT']) && strpos($_SERVER['HTTP_ACCEPT'], 'application/json') !== false;

function finish($ok, $error = '') {
    global $wantsJson;
    if ($wantsJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'error' => $error]);
    } else {
        header('Location: ' . ($ok ? 'contact/thanks.html' : 'contact/?error=1'), true, 303);
    }
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); finish(false, 'Send the form from the contact page.'); }

// Spam checks: hidden field must be empty and the form must have been open for at least 3 seconds
if (!empty($_POST['website'])) finish(true);
$ts = isset($_POST['ts']) ? (int)$_POST['ts'] : 0;
if ($ts > 0 && (time() - $ts) < 3) finish(false, 'The form was sent too quickly. Wait a moment and send it again.');

// Rate limit: 5 messages per hour per visitor session
$now = time();
$_SESSION['sent'] = array_filter($_SESSION['sent'] ?? [], function ($t) use ($now) { return $now - $t < 3600; });
if (count($_SESSION['sent']) >= 5) finish(false, 'You have sent several messages in the last hour. Email us directly instead.');

function clean($key, $max = 200) {
    $v = trim((string)($_POST[$key] ?? ''));
    $v = str_replace(["\r", "\n"], ' ', $v);
    return mb_substr($v, 0, $max);
}
$name    = clean('name', 120);
$email   = clean('email', 160);
$org     = clean('organisation', 160);
$country = clean('country', 80);
$service = clean('service', 120);
$budget  = clean('budget', 60);
$message = mb_substr(trim((string)($_POST['message'] ?? '')), 0, 5000);
$consent = !empty($_POST['consent']);

if ($name === '' || $message === '') finish(false, 'Add your name and a short message, then send again.');
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) finish(false, 'Check your email address. It looks incomplete.');
if (!$consent) finish(false, 'Tick the consent box so we can store your message and reply.');

$body  = "New enquiry from the website\n\n";
$body .= "Name: $name\nEmail: $email\nOrganisation: $org\nCountry: $country\nService: $service\nBudget: $budget\n\n";
$body .= "Message:\n$message\n\n";
$body .= "Sent: " . date('Y-m-d H:i') . "  IP: " . ($_SERVER['REMOTE_ADDR'] ?? '') . "\n";

$subject = '=?UTF-8?B?' . base64_encode("Website enquiry: $name" . ($org ? " ($org)" : '')) . '?=';
$headers  = "From: " . SITE_NAME . " <" . FROM_EMAIL . ">\r\n";
$headers .= "Reply-To: $name <$email>\r\n";
$headers .= "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\n";

$mailed = @mail(TO_EMAIL, $subject, $body, $headers, '-f' . FROM_EMAIL);

// Optional: create a Lead in ERPNext
$erpOk = false;
if (ERP_URL !== '' && function_exists('curl_init')) {
    $parts = explode(' ', $name, 2);
    $lead = [
        'first_name'   => $parts[0],
        'last_name'    => $parts[1] ?? '',
        'email_id'     => $email,
        'company_name' => $org,
        'source'       => 'Website',
        'country'      => $country ?: null,
        'notes'        => [['note' => nl2br(htmlspecialchars("Service: $service\nBudget: $budget\n\n$message"))]],
    ];
    $ch = curl_init(rtrim(ERP_URL, '/') . '/api/resource/Lead');
    curl_setopt_array($ch, [
        CURLOPT_POST => true,
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 10,
        CURLOPT_HTTPHEADER => ['Content-Type: application/json', 'Authorization: token ' . ERP_KEY . ':' . ERP_SECRET],
        CURLOPT_POSTFIELDS => json_encode($lead),
    ]);
    curl_exec($ch);
    $erpOk = curl_getinfo($ch, CURLINFO_HTTP_CODE) < 300;
    curl_close($ch);
}

if ($mailed || $erpOk) {
    $_SESSION['sent'][] = $now;
    finish(true);
}
finish(false, 'The server could not send your message. Email us directly at ' . TO_EMAIL . '.');
