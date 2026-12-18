PYTHON ?= python3
CXX ?= g++
CACHE := demo/cache/land.bin
WORLD := $(addprefix src/,world.py ground.py watercity.py hills.py country.py bazaar.py parade.py palace.py flotilla.py signs.py)
.PHONY: all model movie plates loops check verify
all: model plates loops movie
model: $(CACHE)
	mkdir -p model
	$(PYTHON) src/export.py
$(CACHE): $(WORLD)
	$(PYTHON) src/world.py
canal.so: src/canal.cpp
	$(CXX) -Ofast -march=native -std=c++17 -fPIC -shared $< -o $@
plates: canal.so $(CACHE)
	PYTHONPATH=src $(PYTHON) -c 'from show import *;panorama();gallery()'
loops: canal.so $(CACHE)
	$(PYTHON) src/loops.py
demo/river.wav: src/music.py
	mkdir -p demo
	$(PYTHON) src/music.py
demo/silent.mp4: canal.so $(CACHE) src/movie.py src/show.py src/views.py
	$(PYTHON) src/movie.py
movie: demo/silent.mp4 demo/river.wav
	mkdir -p media
	ffmpeg -y -loglevel error -i demo/silent.mp4 -i demo/river.wav -map 0:v:0 -map 1:a:0 -c:v copy -af volume=-3dB -c:a aac -b:a 192k -movflags +faststart -metadata title="南都繁会图 · 金陵入画" media/Nandu.mp4
check: $(CACHE)
	OPENBLAS_NUM_THREADS=1 $(PYTHON) src/check.py
verify:
	blender -b --factory-startup -t 2 --python-exit-code 1 --python src/verify_blender.py
