To run this repo with Azure Machine Learning, follow these steps

## Pre-requisites
1. Contributor access to an Azure subscription
2. a development environment with 
   - the Azure CLI installed (v2.53 tested), logged in, and set to the correct subscription
   - the Azure CLI ml extension installed (v 2.22 tested)
   - Azure CLI defaults set to remove the need to specify resource group, workspace name and location
     ```
     az configure --scope local --defaults group=<resource-group> workspace=<workspace-name> location=<location>
     ```


> :eyes: verify pre-requistes by running the following commands
```bash
az --version
az extension list -o table
az account show -o table
az configure --list-defaults --scope local
```

## Infrastructre setup steps
>:fast_forward: skip these steps if you already have these resources

1. Create a resource group
   ```bash
   az group create --name <resource-group>
   ```
   
2. Create a workspace
   ```bash
   az ml workspace create --name <workspace-name>
   ```

3. Create cpu and gpu compute targets
   First, review subscription quota: [Azure Portal: Quotas](https://ms.portal.azure.com/#view/Microsoft_Azure_Capacity/QuotaMenuBlade/~/myQuotas)
   
   - Filters: Provider: Machine Learning  |  Subscription: <your-subscription> | Region: UK South

   ```bash
   az ml compute list-sizes --query "[?family=='standardDSv2Family']" -o table  
   az ml compute create --type AmlCompute --name cpu-cluster --size Standard_DS3_v2 --min-instances 0 --max-instances 10 --idle-time-before-scale-down 300

   az ml compute list-sizes --query "[?family=='Standard NCASv3_T4 Family']" -o table  # or 'standardNCSv3Family'
   az ml compute create --type AmlCompute --name gpu-cluster --size Standard_NC4as_T4_v3 --min-instances 0 --max-instances 2 --idle-time-before-scale-down 300
   ```
   
   Read more:
   - GPU types [GPU accelerated compute](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/overview?tabs=breakdownseries%2Cgeneralsizelist%2Ccomputesizelist%2Cmemorysizelist%2Cstoragesizelist%2Cgpusizelist%2Cfpgasizelist%2Chpcsizelist#gpu-accelerated)
   - NC V100s: [standardNCSv3Family](https://learn.microsoft.com/en-us/azure/virtual-machines/ncv3-series)
   

   ## Create Job dependencies:

   ### Environments
    ```bash
    # cp environment/DCVAE-Climate.yml azure/definitions/environments/DCVAE-Climate.yml
    # review the edits made to the version for azure
    # - comment the PYTHONPATH setting
    # - add azureml-mflow for logging (optional)

    az ml environment create --file environment.yml
    ```


