FROM ubuntu:22.04

# Install non-python dependencies
RUN apt update && apt-get install -y --no-install-recommends \
    git \
    gpg \
    wget \
    curl \
    ca-certificates \
    build-essential \
    parallel \
    && rm -rf /var/lib/apt/lists/*

#  get miniconda
RUN wget --no-check-certificate https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh 

# install miniconda
ENV PATH="/root/miniconda3/bin:$PATH"
RUN mkdir /root/.conda && bash Miniconda3-latest-Linux-x86_64.sh -b

# create conda environment
COPY conda.yml conda.yml
RUN conda init bash \
    && . ~/.bashrc \
    && conda env create -f conda.yml \
    && conda activate custom 

# prioritise custom environment packages
ENV PATH="/root/miniconda3/envs/custom/bin:$PATH"


