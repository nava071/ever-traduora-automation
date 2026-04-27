import os
result = []
result.append(str(os.path.exists('C:/Users/nava0/Projects/Personal/ever-traduora-automation/execution_commands.md')))
files = os.listdir('C:/Users/nava0/Projects/Personal/ever-traduora-automation/')
md_files = [f for f in files if f.endswith('.md')]
result.append(f"MD files: {md_files}")
result.append(f"All files count: {len(files)}")
with open('C:/Users/nava0/Projects/Personal/ever-traduora-automation/_check_output.txt', 'w') as f:
    f.write('\n'.join(result))
