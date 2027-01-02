# waits for the checks of the current wt-main commit, then publishes it
cd /home/user/wt-main; h=$(git rev-parse HEAD); b=$(git branch --show-current)
for i in $(seq 1 40); do s=$(gh api "repos/errajat060/energy-modelling-projects/actions/runs?head_sha=$h" --jq '.workflow_runs[]|.status+"/"+(.conclusion//"-")' | tr '\n' ' '); [ -n "$s" ] && ! echo "$s" | grep -vqE '^(completed/[a-z]+ )+$' && break; sleep 7; done
if echo "$s" | grep -qE '^(completed/success )+$'; then git push -q origin $b:main 2>&1 | grep -iE 'error|reject'; echo "portfolio MERGED $(git ls-remote origin refs/heads/main | cut -c1-7) $s"; else echo "portfolio NOT MERGED $s"; fi
