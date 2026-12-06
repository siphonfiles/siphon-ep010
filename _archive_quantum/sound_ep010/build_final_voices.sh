#!/bin/sh
# Ep. 010 final voice set: v1 (76 lines) + the retakes chosen after ASR on two models.
#   c6 <- c6_s3 ("Siphon Files" heard right by both models), e3 <- e3_s2 ("qubits", not "core bits"),
#   w1 <- w1_s3 (no extra syllables after "Bitcoin")
#   fix2: h5 <- h5_cue2 ("qubits", not cupboards), w6 <- w6_s3 (no doubled "earlier"),
#         x5 <- x5_s4 (new text: "six to seven million", consistent with ep. 008)
# Usage: sh build_final_voices.sh <out_dir>   (run from the repo, needs origin/voice-tests fetched)
set -e
OUT=$1; mkdir -p "$OUT" /tmp/_vt
for d in ep010-v1-p1 ep010-v1-p2 ep010-fix1 ep010-fix2; do git archive origin/voice-tests lines/$d | tar -x -C /tmp/_vt; done
cp /tmp/_vt/lines/ep010-v1-p1/*.wav /tmp/_vt/lines/ep010-v1-p2/*.wav "$OUT"/
cp /tmp/_vt/lines/ep010-fix1/c6_s3.wav "$OUT"/c6.wav
cp /tmp/_vt/lines/ep010-fix1/e3_s2.wav "$OUT"/e3.wav
cp /tmp/_vt/lines/ep010-fix1/w1_s3.wav "$OUT"/w1.wav
cp /tmp/_vt/lines/ep010-fix2/h5_cue2.wav "$OUT"/h5.wav
cp /tmp/_vt/lines/ep010-fix2/w6_s3.wav "$OUT"/w6.wav
cp /tmp/_vt/lines/ep010-fix2/x5_s4.wav "$OUT"/x5.wav
