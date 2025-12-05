#!/usr/bin/env python

# Retrieve a soil temperature file from ERA5-land

# This is just an easy way to get a high-resolution land mask for plotting

import os
import cdsapi

## >>azureml edit
# environment needs to have azureml-mlflow installed
import mlflow

import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--storage_location', type=str, help='mounted output directory')
args, _ = parser.parse_known_args()

mountpoint = args.storage_location

# OPTIONAL - Log parameters, metrics, and artifacts
# write a file to the output directory - Special location that will be uploaded to the run logs at the end of the run
os.makedirs("./outputs", exist_ok=True)
with open("./outputs/test.txt", "w") as f:
    f.write("Hello, World!")

# use mlflow to log to the run during execution
mlflow.log_param("storage_location", mountpoint)
mlflow.log_artifact("./outputs/test.txt", "mymlflowartifacts")
mlflow.log_metric("metric", 1.0)
mlflow.log_metric("metric", 2.0)

opdir ="%s/ERA5/monthly/reanalysis" % mountpoint
#opdir ="%s/ERA5/monthly/reanalysis" % os.getenv("SCRATCH")

## >> end azureml edit

if not os.path.isdir(opdir):
    os.makedirs(opdir, exist_ok=True)

if not os.path.isfile("%s/land_mask.nc" % opdir): # Only bother if we don't have it

    c = cdsapi.Client()

    # Variable and date are arbitrary
    # Just want something that is only defined in land grid-cells.

    ctrlB = {
        'variable': 'soil_temperature_level_1',
        'year': '2001',
        'month': '03',
        'time': '00:00',
        'format': 'netcdf',
        'product_type': 'monthly_averaged_reanalysis',
    }

    c = cdsapi.Client()
    c.retrieve(
        "reanalysis-era5-land-monthly-means",
        ctrlB,
        "%s/%s.nc" % (opdir, 'land_mask'),
    )
