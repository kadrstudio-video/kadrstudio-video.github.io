import subprocess, os

src = '/downloads/rating-edit-demo-v1-44772495.mp4'
dst = 'files/samples/sample-rating-edit.mp4'
poster = 'files/samples/poster-rating-edit.jpg'

subprocess.run(['cp', src, dst], check=True)
# poster from the serum frame (t=6), 1080x1920 to match the other posters
subprocess.run(['ffmpeg', '-v', 'error', '-ss', '6', '-i', src, '-frames:v', '1', '-q:v', '3', poster, '-y'], check=True)
print('video', os.path.getsize(dst), 'poster', os.path.getsize(poster))

p = 'en/samples/index.html'
s = open(p, encoding='utf-8').read()

old = ''' <section>
  <h2>2) Reels — demo edits</h2>
  <p class="licensed">Demo edits on illustrative footage, not client work</p>
  <p class="meta">Five samples · script, edit and burned-in captions by us</p>
  <div class="grid">'''
new = ''' <section>
  <h2>2) Illustrative samples</h2>
  <p class="licensed">Demo edits on illustrative footage, not client work</p>
  <p class="meta">Six samples · script, edit and burned-in captions by us</p>
  <div class="grid">
   <figure>
    <video controls muted loop playsinline preload="metadata" poster="/files/samples/poster-rating-edit.jpg" width="1080" height="1920">
     <source src="/files/samples/sample-rating-edit.mp4" type="video/mp4">
     Your browser cannot play this video. <a href="/files/samples/sample-rating-edit.mp4">Download it</a>.
    </video>
    <figcaption>Rating edit — format demo. Stock footage, illustrative scores, not client work.</figcaption>
   </figure>'''
assert old in s
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('videos now:', s.count('<video'))
