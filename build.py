import os
import re
import sys

DOCS_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(DOCS_DIR, 'template.html')

ERROR_METADATA = {
    '400': {'tag': 'ERR_BAD_REQUEST', 'heading': 'Malformed request.', 'desc': 'The server could not understand the request due to invalid syntax.', 'status': '400 Bad Request', 'filename': 'bad_request.html', 'title_suffix': '— Malformed request.'},
    '401': {'tag': 'ERR_UNAUTHORIZED', 'heading': 'Authentication required.', 'desc': 'You need valid credentials to access this resource.', 'status': '401 Unauthorized', 'filename': 'unauthorized.html', 'title_suffix': '— Authentication required.'},
    '403': {'tag': 'ERR_FORBIDDEN', 'heading': 'Access denied.', 'desc': 'You do not have permission to view this directory or page.', 'status': '403 Forbidden', 'filename': 'forbidden.html', 'title_suffix': '— Access denied.'},
    '404': {'tag': 'ERR_NOT_FOUND', 'heading': 'Dead end. Nothing here.', 'desc': "The page you tried to reach doesn't exist, was renamed, or never existed in the first place.", 'status': '404 Not Found', 'filename': 'not_found.html', 'title_suffix': '— Dead end. Nothing here.'},
    '500': {'tag': 'ERR_SERVER_FAULT', 'heading': 'Internal server error.', 'desc': 'The server encountered an unexpected condition and could not fulfill the request.', 'status': '500 Internal Server Error', 'filename': 'internal_server_error.html', 'title_suffix': '— Internal server error.'},
    '502': {'tag': 'ERR_BAD_GATEWAY', 'heading': 'Upstream server offline.', 'desc': 'The server received an invalid response from the upstream service.', 'status': '502 Bad Gateway', 'filename': 'bad_gateway.html', 'title_suffix': '— Upstream server offline.'},
    '503': {'tag': 'ERR_MAINTENANCE', 'heading': 'Service unavailable.', 'desc': 'The server is currently overloaded or undergoing scheduled maintenance.', 'status': '503 Service Unavailable', 'filename': 'maintenance.html', 'title_suffix': '— Service unavailable.'}
}

try:
    with open(TEMPLATE_PATH, 'r', encoding='utf-8') as f:
        template_content = f.read()
except IOError as e:
    print(f"[❌ FATAL] Could not read template file '{os.path.basename(TEMPLATE_PATH)}': {e}", file=sys.stderr)
    sys.exit(1)

def generate_docs():

    generated_count = 0

    for code, metadata in ERROR_METADATA.items():
        filename = metadata['filename']

        current_content = template_content

        current_content = current_content.replace('%%CODE%%', code)
        current_content = current_content.replace('%%TAG%%', metadata['tag'])
        current_content = current_content.replace('%%HEADING%%', metadata['heading'])
        current_content = current_content.replace('%%DESCRIPTION%%', metadata['desc'])
        current_content = current_content.replace('%%STATUS%%', metadata['status'])
        current_content = current_content.replace('%%SUFFIX%%', metadata['title_suffix'])

        js_block = f"""const current = {{
  'code': '{code}',
  'tag': '{metadata['tag']}',
  'heading': '{metadata['heading']}',
  'desc': '{metadata['desc']}',
  'status': '{metadata['status']}'
}};"""

        current_content = current_content.replace('%%CODE%%', js_block)


        output_path = os.path.join(DOCS_DIR, filename)

        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(current_content)
            print(f"Generated {filename} from template.")
            generated_count += 1
        except IOError as e:
            print(f"[ERROR] Failed to write {filename}: {e}", file=sys.stderr)

    print(f'[SUCCESS] {generated_count} HTML files successfully generated/overwritten using the template.')

if __name__ == "__main__":
    generate_docs()
