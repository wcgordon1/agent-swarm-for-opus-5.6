#!/bin/zsh
# turn.sh <lane> <command...>
# Runs one heavy command per lane at a time on this computer, first come, first served.
# Lanes: check (checks and builds), browser (browser and simulator tests), look (screenshots of at most two minutes).
# Every project on the computer shares the queue. Written for macOS (lockf). Falls back to flock on Linux, which has not been tried.
if (( $# < 2 )); then print -u2 "usage: turn.sh <lane> <command...>"; exit 64; fi
lane=$1; shift
# A command that already holds this lane may call turn.sh again. It goes straight on, or it would wait for itself.
if [[ " $TURN_HELD " == *" $lane "* ]]; then "$@"; exit $?; fi
home=${TURN_HOME:-$HOME/.cache/agent-turns}/$lane
mkdir -p "$home/queue" || exit 73
zmodload zsh/datetime
ticket=$home/queue/$EPOCHREALTIME.$$
: > "$ticket"
trap 'rm -f "$ticket"' EXIT
trap 'exit 130' INT TERM HUP
while true; do
  ahead=0
  for other in "$home"/queue/*(N); do
    [[ $other == "$ticket" ]] && break
    # The process number may belong to another program by now, so look at its name too.
    if [[ "$(ps -o command= -p "${other##*.}" 2>/dev/null)" == *turn.sh* ]]; then ahead=1; break; fi
    rm -f "$other" # Nobody waits with this ticket any more.
  done
  (( ahead )) || break
  sleep 1
done
export TURN_HELD="$TURN_HELD $lane"
if command -v lockf >/dev/null; then lockf -k "$home/lock" "$@"; else flock "$home/lock" "$@"; fi
exit $?
