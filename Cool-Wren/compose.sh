#!/bin/sh
set -eu
mkdir -p out
{
 cat wren/server.txt
 printf '\ndata LAMP_PAGE = '
 od -An -tx1 -v app/page.html | xargs
 cat app/harbour.txt
} >os/programs/harbour.txt
cp os/programs/harbour.txt out/
cp os/lib/os.txt os/lib/net.txt os/lib/words.txt out/
bin/humboldt make out/harbour.txt out/harbour.hb
