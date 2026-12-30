<?php
// Le due pagine del negozio scritte in PHP: la foto del profilo e il pannello di amministrazione.
require __DIR__ . '/pagina.php';

const CARICATI = '/run/lab/uploads/';

/** Chi visita il negozio: viaggia dentro il cookie «profilo». */
class Profilo
{
    public string $nome = 'ospite';
    public string $ruolo = 'utente';
}

$percorso = rtrim(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH), '/');

if (str_starts_with($percorso, '/uploads/')) {
    // VULNERABILE: dalla cartella dei file caricati il server esegue anche il PHP.
    return false;
}

if (getenv('LAB') === 'p08' && $percorso === '/profilo') {
    $avviso = '';
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        $foto = $_FILES['foto'] ?? null;
        if ($foto && $foto['error'] === UPLOAD_ERR_OK) {
            // VULNERABILE: nessun controllo sul tipo, e il file conserva il nome scelto dall'utente.
            $nome = basename($foto['name']);
            move_uploaded_file($foto['tmp_name'], CARICATI . $nome);
            $url = '/uploads/' . rawurlencode($nome);
            $avviso = '<p class="avviso">Foto salvata: <a href="' . sicuro($url) . '">' . sicuro('/uploads/' . $nome) . '</a></p>'
                . '<p><img src="' . sicuro($url) . '" alt="La tua foto" width="160"></p>';
        } else {
            $avviso = '<p class="errore" role="alert">Scegli un file, al massimo di 4 MB.</p>';
        }
    }
    pagina('Il tuo profilo', '<p>Carica la foto che gli altri clienti vedranno accanto alle tue recensioni.</p>' . $avviso
        . '<form method="post" enctype="multipart/form-data"><label for="foto">Foto del profilo</label>'
        . '<input id="foto" name="foto" type="file"><button>Carica</button></form>');
    return true;
}

if (getenv('LAB') === 'p10' && $percorso === '/admin') {
    if (!isset($_COOKIE['profilo'])) {
        $_COOKIE['profilo'] = base64_encode(serialize(new Profilo()));
        setcookie('profilo', $_COOKIE['profilo'], ['path' => '/']);
    }
    // VULNERABILE: l'oggetto si ricostruisce da un dato che l'utente può riscrivere, e nessuno ne verifica la firma.
    $profilo = @unserialize((string) base64_decode($_COOKIE['profilo']));
    if (!$profilo instanceof Profilo) {
        pagina('Pannello di amministrazione', '<p class="errore">Il cookie <code>profilo</code> non è un oggetto valido. '
            . 'Controlla le lunghezze delle stringhe, oppure cancella il cookie e ricarica la pagina.</p>', 400);
    } elseif ($profilo->ruolo !== 'admin') {
        pagina('Pannello di amministrazione', '<p class="errore">Ciao ' . sicuro($profilo->nome) . ', il tuo ruolo è <code>'
            . sicuro($profilo->ruolo) . '</code>. Qui entra soltanto chi ha il ruolo <code>admin</code>.</p>', 403);
    } else {
        pagina('Pannello di amministrazione', '<div class="flag"><p>Il server ti ha creduto: sei amministratore. La flag è:</p><code>'
            . sicuro(file_get_contents('/run/lab/admin.txt')) . '</code><p>Copiala nella pagina del laboratorio, sul sito del corso.</p></div>');
    }
    return true;
}

pagina('Pagina non trovata', '<p>Questo indirizzo nel negozio non c’è.</p><p><a href="/negozio">Torna al negozio</a></p>', 404);
return true;
