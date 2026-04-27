import sys

file_path = "c:\\Personal\\20260427整理-Nano Banana Pro 錦囊妙計：資訊圖表生成的工程化方法\\Class Github Page\\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

# The corrupted part starts exactly at the comment "<!-- 卡片 3: CLI 與 進階工具 (跨兩欄) -->"
# We know the content from line 0 to 665 is perfect. (Line 666 is 0-indexed index 665)
# Wait, let's explicitly find the exact index.
start_idx = -1
end_idx = -1

for i, line in enumerate(lines):
    if "<!-- 卡片 3: CLI 與 進階工具 (跨兩欄) -->" in line and start_idx == -1:
        start_idx = i
        break

# The good part resumes at `<div class="flex justify-between items-end mb-4 border-b border-slate-200 pb-2">` followed by `<span class="w-1.5 h-6 bg-[#f97316] inline-block rounded-sm"></span> 觀看課程`
for i in range(start_idx, len(lines)):
    if '<div class="flex justify-between items-end mb-4 border-b border-slate-200 pb-2">' in lines[i]:
        end_idx = i
        break

if start_idx == -1 or end_idx == -1:
    print("Error finding markers!", start_idx, end_idx)
    sys.exit(1)

# The correct HTML to replace this gap:
correct_html = """                        <!-- 卡片 3: CLI 與 進階工具 (跨兩欄) -->
                        <div class="md:col-span-2 bg-slate-900 rounded-3xl p-8 text-white relative overflow-hidden group">
                            <!-- 裝飾用背景 -->
                            <div class="absolute top-0 right-0 w-64 h-64 bg-blue-500/10 rounded-full blur-3xl -mr-20 -mt-20"></div>

                            <div class="relative z-10 flex flex-col lg:flex-row gap-10">
                                <div class="lg:w-1/2">
                                    <div class="flex items-center gap-4 mb-6">
                                        <div class="w-12 h-12 bg-white/10 text-white rounded-2xl flex items-center justify-center">
                                            <i class="fas fa-terminal text-xl"></i>
                                        </div>
                                        <h3 class="font-black text-xl">工程化進階工具</h3>
                                    </div>

                                    <div class="space-y-6">
                                        <div class="space-y-3">
                                            <p class="text-sm font-bold text-blue-300 flex items-center gap-2">
                                                <i class="fas fa-microchip"></i> Nano Banana Pro MCP (4K 支援)
                                            </p>
                                            <p class="text-xs text-slate-400 leading-relaxed">修正官方 Bug 並支持 4K 高畫質生成，一鍵安裝指令：</p>
                                            <code class="block p-3 bg-white/5 border border-white/10 rounded-xl font-mono text-[10px] text-orange-300">gemini extensions install https://github.com/doggy8088/nanobanana</code>
                                        </div>
                                        <div class="space-y-3">
                                            <p class="text-sm font-bold text-green-300 flex items-center gap-2">
                                                <i class="fas fa-file-pdf"></i> pdf-to-images 批次轉檔
                                            </p>
                                            <p class="text-xs text-slate-400 leading-relaxed">高品質 PDF 轉 PNG 工具，實現更多大膽的想法！</p>
                                            <code class="block p-3 bg-white/5 border border-white/10 rounded-xl font-mono text-[10px] text-orange-300">npx -y @willh/pdf-to-images -i sample.pdf</code>
                                        </div>
                                    </div>
                                </div>

                                <div class="lg:w-1/2 flex flex-col justify-between">
                                    <div class="space-y-4">
                                        <h4 class="text-sm font-bold text-slate-300 uppercase tracking-widest border-b border-white/10 pb-2">其他推薦工具</h4>
                                        <a href="https://chromewebstore.google.com/detail/chatgpt-%E8%90%AC%E8%83%BD%E5%B7%A5%E5%85%B7%E7%AE%B1/fmijcafgekkphdijpclfgnjhchmiokgp" target="_blank" class="block p-4 bg-white/5 rounded-2xl border border-white/10 hover:bg-white/10 transition group/item">
                                            <p class="font-bold group-hover/item:text-blue-400 transition-colors">ChatGPT 萬能工具箱</p>
                                            <p class="text-[10px] text-slate-500 mt-1">支援自動化貼圖與全自動生圖工作流 (tool=image)</p>
                                        </a>
                                        <a href="https://learn.duotify.com/user/webapps/image-creator/" target="_blank" class="block p-4 bg-orange-500/10 rounded-2xl border border-orange-500/20 hover:bg-orange-500/20 transition group/item">
                                            <p class="font-bold text-orange-400">多奇生圖工坊 🎁</p>
                                            <p class="text-[10px] text-orange-400/60 mt-1">集 OpenAI / Gemini / 自動化於一身的強大好物</p>
                                        </a>
                                    </div>

                                    <!-- Discord 入口小卡 -->
                                    <div class="mt-8 pt-8 border-t border-white/10 flex items-center justify-between">
                                        <p class="text-[10px] text-slate-500 italic">有任何問題？歡迎在 Discord 頻道許願喔！</p>
                                        <i class="fab fa-discord text-xl text-[#5865F2] animate-bounce"></i>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="bg-white p-5 border-t border-slate-100 flex items-center justify-between px-8">
                    <p class="text-xs text-slate-500 font-bold">最後 別忘了加入我們的 Discord 社群，裡面隨時可以提問或許願喔！😊</p>
                    <i class="fas fa-arrow-right text-orange-400 animate-pulse hidden md:block"></i>
                </div>
            </div>
        </div>
    </section>

    <!-- Section: 觀看課程 -->
    <section class="max-w-4xl mx-auto py-12 px-5 font-sans relative">

"""

# Combine
new_lines = lines[:start_idx] + [correct_html] + lines[end_idx:]

with open(file_path, "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print(f"Successfully repaired. Replaced from line {start_idx+1} to {end_idx}.")
