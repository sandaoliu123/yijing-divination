import os
import tarfile
import tempfile
import requests
import sys

def main():
    print("Preparing deployment...")
    
    project_path = r'd:\project_wolf\mowen'
    
    # Create tar.gz
    tarball_path = tempfile.mktemp(suffix='.tgz')
    print(f"Tarball path: {tarball_path}")
    
    try:
        file_count = 0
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
                    file_count += 1
        
        print(f"Creating deployment package... ({file_count} files)")
        
        # Check file size
        file_size = os.path.getsize(tarball_path)
        print(f"Tarball size: {file_size / 1024:.2f} KB")
        
        # Deploy
        deploy_endpoint = "https://claude-skills-deploy.vercel.com/api/deploy"
        print(f"Deploying to {deploy_endpoint}...")
        
        with open(tarball_path, 'rb') as f:
            files = {'file': ('project.tgz', f, 'application/gzip')}
            data = {'framework': 'null'}
            
            response = requests.post(deploy_endpoint, files=files, data=data, timeout=60)
        
        print(f"Response status: {response.status_code}")
        
        if response.status_code != 200:
            print(f"Error response: {response.text}")
            return
        
        try:
            result = response.json()
        except Exception as e:
            print(f"Failed to parse JSON: {e}")
            print(f"Response text: {response.text}")
            return
        
        if 'error' in result:
            print(f"Error: {result['error']}")
            return
        
        print("\n✓ Deployment successful!")
        print(f"\nPreview URL: {result['previewUrl']}")
        print(f"Claim URL:   {result['claimUrl']}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        if os.path.exists(tarball_path):
            try:
                os.unlink(tarball_path)
            except:
                pass

if __name__ == "__main__":
    main()
