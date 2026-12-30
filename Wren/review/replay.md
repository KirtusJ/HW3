# Live reproduction

Build Wren from the parent README on Linux. Copy review/launch-probe.txt into the Wren build directory. The observer writes a fresh guest.pcap in the current directory. Use timing.py on the new guest.pcap to reproduce the timing table. Use only the disposable virtual guest and loopback clients.

```sh
bin/humboldt run launch-probe.txt --allow commands --allow log
```

After both ready lines appear in valid-serial.log, use a second terminal in the kit. Use an empty output folder. The original test used curl 8.14.1.

```sh
mkdir fresh
curl -q --noproxy '*' -fsS --http1.1 -H 'Connection: close' --parallel --parallel-immediate --parallel-max 12 --max-time 15 -o 'fresh/event-#1' -w '%{filename_effective} %{http_code} %{time_starttransfer} %{time_total} %{size_download} %{conn_id} %{exitcode} %{time_connect} %{time_queue}\n' 'http://127.0.0.1:19200/pulse?round=[1-240]' > fresh.tsv
bin/humboldt run checks/events.txt =240 --read fresh
```

Stop the guest before reading its trace. For the comparison launch python3 comparator.py from review/. Repeat the same curl and validation commands using port 19300 and a new output directory. The second test used individual curl processes with the same HTTP options, twelve launched back to back or with 50 ms between starts. Wait for all twelve bodies before starting each successive group. Run burst then spaced, three times. The second trace covers those six groups in a new guest.
