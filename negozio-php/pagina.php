<?php
// La cornice delle pagine, uguale a quella del resto del negozio.
function pagina(string $titolo, string $corpo, int $stato = 200): void
{
    http_response_code($stato);
    header('Content-Type: text/html; charset=utf-8');
    ?><!doctype html>
<html lang="it">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title><?= $titolo ?> — ACME</title>
  <link rel="icon" href="data:,">
  <link rel="stylesheet" href="/static/acme.css">
</head>
<body>
  <header class="testata">
    <a class="marchio" href="/negozio">ACME</a>
    <nav aria-label="Negozio">
      <a href="/cerca">Cerca</a>
      <a href="/carrello">Carrello</a>
      <a href="/account">Account</a>
      <a href="/assistenza">Assistenza</a>
    </nav>
  </header>
  <main><h1><?= $titolo ?></h1><?= $corpo ?></main>
  <footer>
    <p>ACME è un’azienda fittizia. Questo negozio è vulnerabile apposta: usalo solo sul tuo computer.</p>
    <p><a href="/negozio#laboratori">Tutti i laboratori</a></p>
  </footer>
</body>
</html><?php
}

function sicuro(string $testo): string
{
    return htmlspecialchars($testo, ENT_QUOTES);
}
