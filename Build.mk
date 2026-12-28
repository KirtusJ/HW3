# Isolated DAG, invoked by ./wh. No shared generated intermediates.
.DELETE_ON_ERROR:
.PHONY: film
film: index.html
S := $${WH_ROOT}/src
RUN = "$${H}" run
%.part:
	$(RUN) "$(S)/$*.hn" --output $@
motion.wasm:
	$(RUN) "$(S)/Kernel.hn" --output $@
pedal.wh:
	$(RUN) "$(S)/Pedal.hn" =1000 --output $@
full.wh: pedal.wh
	$(RUN) "$(S)/Join.hn" $< "$(S)/Ride.wh" "$(S)/Lens.wh" --output $@
stage.svg: Coast.part Cycle.part Rider.part
	$(RUN) "$(S)/Scene.hn" $^ --output $@
motion.css: full.wh motion.wasm
	$(RUN) "$(S)/Web.hn" $< =css motion.wasm --output $@
first.svg: full.wh stage.svg motion.wasm
	$(RUN) "$(S)/Web.hn" $< =pagecheck stage.svg motion.wasm --output $@
player.css:
	$(RUN) "$(S)/Player.hn" --output $@
index.html: stage.svg motion.css player.css first.svg
	$(RUN) "$(S)/Screen.hn" stage.svg motion.css player.css --output $@
# A frozen checkout contains the exact files consumed by both renderers.
.PHONY: offline bundle
offline: offline.html
bundle: index.html source.html
source.html:
	$(RUN) "$(S)/Source.hn" --read "$${WH_ROOT}" --output $@
source.part:
	$(RUN) "$(S)/Source.hn" =embed --read "$${WH_ROOT}" --output $@
offline.html: stage.svg motion.css player.css first.svg source.part
	$(RUN) "$(S)/Screen.hn" stage.svg motion.css player.css source.part --output $@
