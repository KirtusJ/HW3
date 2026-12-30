#!/bin/sh
set -eu
{
tools/humboldt run src/pack.txt =page_css pages/style.css
tools/humboldt run src/pack.txt =scenery pages/coast.svg
tools/humboldt run src/pack.txt =brand pages/header.html
tools/humboldt run src/pack.txt =login_form pages/login.html
} >stage/assets.txt
