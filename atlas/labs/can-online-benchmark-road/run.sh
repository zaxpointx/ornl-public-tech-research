#!/bin/sh
# Lab driver for ORNL's online CAN benchmark (695a24e) on ROAD. Run from the repo root:
#   sh atlas/labs/can-online-benchmark-road/run.sh <step> [step ...]
# ORNL code: .cache/src/bench-online-695a24e/code/helpers.py, imported unchanged.
# Ours: everything in this folder, including shim/signal_based_preprocess_functions.py.
#
# Isolation: env -i (scrubbed environment) and python -s -B. Not -I, because -I
# implies -E, which would ignore PYTHONHASHSEED (choice B9). sys.path[0] is this
# lab folder; the driver then adds shim/ and the clone's code/ explicitly.
# Caps per step: wall 1800 s (perl alarm, plus SIGALRM in the driver), CPU 1800 s
# per process (ulimit -t), memory 8 GiB on the summed RSS of the driver and its
# workers (watchdog, exit 97; macOS does not enforce RLIMIT_AS), processes =
# current user count + 16, 8 pool workers, BLAS/OpenMP threads 1.
# /usr/bin/time -l records the main process's wall time and peak RSS.
set -e
L=atlas/labs/can-online-benchmark-road
PY=.cache/venv-online/bin/python
NB=.cache/src/bench-online-695a24e/notebooks/Compute-performance-metrics-ROAD-average.ipynb
ulimit -t 1800
ulimit -u $(( $(ps -U $(id -u) | wc -l) + 16 ))
mkdir -p $L/raw
E="env -i PATH=/usr/bin:/bin PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
E1="env -i PATH=/usr/bin:/bin PYTHONHASHSEED=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
G="$PY -s -B $L/run_grid.py"
HW="--training ambient_highway_street_driving_long"
cap() { name=$1; shift; perl -e 'alarm(shift); exec(@ARGV)' 1800 /usr/bin/time -l "$@" > $L/raw/$name.stdout 2> $L/raw/$name.time; }
for step in "$@"; do
  date -u +"%FT%TZ start $step" >> $L/raw/run_log.txt
  case $step in
    env)
      { date -u +%FT%TZ; sw_vers; uname -mr; sysctl -n machdep.cpu.brand_string; echo "ncpu: $(sysctl -n hw.ncpu)"; echo "mem_bytes: $(sysctl -n hw.memsize)";
        $PY -VV; echo "clone HEAD: $(git -C .cache/src/bench-online-695a24e rev-parse HEAD)";
        echo "clone status: [$(git -C .cache/src/bench-online-695a24e status --porcelain)]";
        echo "helpers.py sha256: $(shasum -a 256 .cache/src/bench-online-695a24e/code/helpers.py)";
        echo "road.zip md5: $(md5 -q .cache/data/road/road.zip)"; echo '--- uv pip freeze';
        uv pip freeze --python $PY; } > $L/raw/environment.txt 2>&1 ;;
    ref)    cap ref $E $PY -I $L/ref.py $NB $L/raw/paper_reference.json ;;
    unit)   cap unit $E $PY -s -B $L/unit_checks.py $L/raw/unit_checks.json ;;
    b9s0)   cap b9_seed0 $E $G --set attacks --grid b9 --out $L/raw/b9_seed0.json ;;
    b9s1)   cap b9_seed1 $E1 $G --set attacks --grid b9 --out $L/raw/b9_seed1.json ;;
    r0)     cap r0_basic_hold_full $E $G --set attacks --grid full --keep-raw --out $L/raw/r0_basic_hold_full.json.gz ;;
    r0red)  cap r0_basic_hold_reduced $E $G --set attacks --grid reduced --out $L/raw/r0_basic_hold_reduced.json ;;
    r0hw)   cap r0_highway_hold_full $E $G --set attacks --grid full --training ambient_highway_street_driving_long --out $L/raw/r0_highway_hold_full.json ;;
    r0hwlin) cap r0_highway_linear_full $E $G --set attacks --grid full --interp linear $HW --out $L/raw/r0_highway_linear_full.json ;;
    r0hwred) cap r0_highway_hold_reduced $E $G --set attacks --grid reduced $HW --out $L/raw/r0_highway_hold_reduced.json ;;
    tcorr)  cap check_training_corr $E $PY -s -B $L/check_training_corr.py $L/raw/check_training_corr.json ;;
    r0lin)  cap r0_basic_linear_full $E $G --set attacks --grid full --interp linear --out $L/raw/r0_basic_linear_full.json ;;
    q1raw)  cap q1_crops_reduced_s0_unscreened $E $G --set crops --grid reduced --reps 20 --seed 0 --no-screen $HW --out $L/raw/q1_crops_reduced_s0_unscreened.json ;;
    q1)     cap q1_crops_reduced_s0 $E $G --set crops --grid reduced --reps 20 --seed 0 $HW --out $L/raw/q1_crops_reduced_s0.json ;;
    q1full) cap q1_crops_full_s100 $E $G --set crops --grid full --reps 3 --seed 100 $HW --out $L/raw/q1_crops_full_s100.json ;;
    q1full2) cap q1_crops_full_s101 $E $G --set crops --grid full --reps 8 --seed 101 $HW --out $L/raw/q1_crops_full_s101.json ;;
    q1full3) cap q1_crops_full_s102 $E $G --set crops --grid full --reps 8 --seed 102 $HW --out $L/raw/q1_crops_full_s102.json ;;
    q2s)    cap q2_preinj_scaled_full $E $G --set preinj --labels scaled --grid full $HW --out $L/raw/q2_preinj_scaled_full.json ;;
    q2sr)   cap q2_preinj_scaled_reduced $E $G --set preinj --labels scaled --grid reduced $HW --out $L/raw/q2_preinj_scaled_reduced.json ;;
    q2h)    cap q2_preinj_half_full $E $G --set preinj --labels half --grid full $HW --out $L/raw/q2_preinj_half_full.json ;;
    q3r0)   cap q3_corr_attacks_full $E $G --detector correlation --set attacks --grid full $HW --out $L/raw/q3_corr_attacks_full.json ;;
    q3red)  cap q3_corr_attacks_reduced $E $G --detector correlation --set attacks --grid reduced $HW --out $L/raw/q3_corr_attacks_reduced.json ;;
    q3q1)   cap q3_corr_crops_reduced_s0 $E $G --detector correlation --set crops --grid reduced --reps 20 --seed 0 $HW --out $L/raw/q3_corr_crops_reduced_s0.json ;;
    q3q2)   cap q3_corr_preinj_scaled_reduced $E $G --detector correlation --set preinj --labels scaled --grid reduced $HW --out $L/raw/q3_corr_preinj_scaled_reduced.json ;;
    diagnan) cap diag_corr_nan $E $PY -s -B $L/diag_corr_nan.py $L/raw/diag_corr_nan.json ;;
    summ)   cap summarize $E $PY -I $L/summarize.py $L/raw $L ;;
    *) echo "unknown step $step"; exit 2 ;;
  esac
  date -u +"%FT%TZ end $step" >> $L/raw/run_log.txt
done
