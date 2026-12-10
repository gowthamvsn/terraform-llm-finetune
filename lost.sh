export PATH=/mnt/storage/midas/bin:$PATH
cd /mnt/storage/midas/terraform-llm-finetune
for n in $(comm -23 <(sed 's#.*/##' base_good.txt | sort) <(sed 's#.*/##' sft_good.txt | sort)); do
  (cd sft_test/$n && terraform init -input=false >/dev/null 2>&1; terraform validate -no-color 2>&1 | grep -m1 "Error:\|Warning:")
done | sort | uniq -c
