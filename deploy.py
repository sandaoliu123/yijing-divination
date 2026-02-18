import os
import tarfile
import tempfile
import requests
import json
from datetime import datetime

def deploy_to_vercel(project_path):
    print("Preparing deployment...")
    
    # Create a temporary tarball
    with tempfile.NamedTemporaryFile(suffix='.tgz', delete=False) as tmp:
        tarball_path = tmp.name
    
    try:
        # Create tar.gz file
        with tarfile.open(tarball_path, 'w:gz') as tar:
            for root, dirs, files in os.walk(project_path):
                # Skip node_modules and .git
                if 'node_modules' in dirs:
                    dirs.remove('node_modules')
                if '.git' in dirs:
                    dirs.remove('.git')
                
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, project_path)
                    tar.add(file_path, arcname=arcname)
        
        print("Creating deployment package...")
        
        # Deploy to Vercel
        deploy_endpoint = "https://claude-skills-deploy.vercel.com/api/deploy"
        
        with open(tarball_path, 'rb') as f:
            files = {'file': ('project.tgz', f, 'application/gzip')}
            data = {'framework': 'null'}
            
            print("Deploying...")
            response = requests.post(deploy_endpoint, files=files, data=data)
        
        # Check response
        if response.status_code != 200:
            print(f"Error: HTTP {response.status_code}")
            print(response.text)
            return None
        
        result = response.json()
        
        if 'error' in result:
            print(f"Error: {result['error']}")
            return None
        
        print("\n✓ Deployment successful!")
        print(f"\nPreview URL: {result['previewUrl']}")
        print(f"Claim URL:   {result['claimUrl']}")
        print("\nView your site at the Preview URL.")
        print("To transfer this deployment to your Vercel account, visit the Claim URL.")
        
        return result
        
    finally:
        # Clean up
        if os.path.exists(tarball_path):
            os.unlink(tarball_path)

if __name__ == "__main__":
    project_path = os.path.dirname(os.path.abspath(__file__))
    deploy_to_vercel(project_path)
