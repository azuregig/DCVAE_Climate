#!/bin/bash

sep="\n========================================"
sep2="----------------------------------------"

echo -e "$sep\n>>> Checking OS release:\n$sep2"
uname -m
cat /etc/issue
cat /etc/os-release

echo -e "$sep\n>>> Checking Python Version:\n$sep2"
python --version

echo -e "$sep\n>>> Checking nvidia is available\n$sep2"
lspci | grep -i nvidia

echo -e "$sep\n>>> Checking NVIDIA drivers\n$sep2"
nvidia-smi

echo -e "$sep\n>>> Checking conda\n$sep2"
conda --version
conda env list
conda list >> outputs/conda.txt

echo -e "$sep\n>>> current linux user\n$sep2"
whoami

echo -e "$sep\n>>> home directory\n$sep2"
echo $HOME

echo -e "$sep\n>>> current directory\n$sep2"
pwd

echo -e "$sep\n>>> Listing files in home directory\n$sep2"
ls -la ~/
echo -e "$sep\n>>> Listing files in / directory\n$sep2"
ls -la /
echo -e "$sep\n>>> Listing files in /root directory\n$sep2"
ls -la /root
echo -e "$sep\n>>> Listing files in $HOME directory\n$sep2"
echo $HOME
ls -la $HOME
echo -e "$sep\n>>> changing into ~\n$sep2"
cd ~
pwd
ls -la .

