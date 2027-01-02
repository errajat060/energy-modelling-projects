# bash seen.sh <name>: test result on GitHub and public page
for i in $(seq 1 9); do s=$(gh api "repos/errajat060/$1/actions/runs?per_page=1" --jq '.workflow_runs[]|.status+"/"+(.conclusion//"-")'); case "$s" in completed*) break;; esac; sleep 6; done
echo "$1 tests: $s, page $(curl -s -o /dev/null -w '%{http_code}' https://github.com/errajat060/$1)"
