# Patch mock_runner.js so that requestAnimationFrame terminates after 3 frames
with open('scratch/mock_runner.js', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace(
    'global.requestAnimationFrame = (cb) => setTimeout(cb, 16);',
    '''let frameCount = 0;
global.requestAnimationFrame = (cb) => {
    if (++frameCount <= 3) {
        setTimeout(cb, 16);
    }
};'''
)

with open('scratch/mock_runner.js', 'w', encoding='utf-8') as f:
    f.write(text)

print('Patched mock_runner.js to prevent infinite loops!')
