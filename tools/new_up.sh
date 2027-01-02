# bash new_up.sh <name>: clone the new repository and upload the prepared project
cd /home/user; n=$1; find . -maxdepth 1 -name '*:*' | grep . && exit 1
[ -d $n ] || git clone -q --depth 1 https://github.com/errajat060/$n /home/user/$n || exit 1
python3 up.py $n
