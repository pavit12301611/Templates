# builder_widgets.py - HTML/JS generators for rich domain-specific widgets

def render_widget(widget_type, tpl):
    if widget_type == "pricing_matrix":
        return render_pricing_matrix(tpl)
    elif widget_type == "terminal_sandbox":
        return render_terminal_sandbox(tpl)
    elif widget_type == "stats_metrics":
        return render_stats_metrics(tpl)
    elif widget_type == "product_showcase":
        return render_product_showcase(tpl)
    elif widget_type == "audio_player":
        return render_audio_player(tpl)
    elif widget_type == "kanban_board":
        return render_kanban_board(tpl)
    elif widget_type == "crypto_orderbook":
        return render_crypto_orderbook(tpl)
    elif widget_type == "palette_generator":
        return render_palette_generator(tpl)
    elif widget_type == "font_tester":
        return render_font_tester(tpl)
    elif widget_type == "button_library":
        return render_button_library(tpl)
    else:
        return render_stats_metrics(tpl)

def render_pricing_matrix(tpl):
    return """
    <div class="widget-section">
      <div style="text-align: center; margin-bottom: 32px;">
        <span class="badge-pill"><i class="fa-solid fa-tags"></i> Flexible Plans</span>
        <h2>Transparent, Predictable Pricing</h2>
        <p style="color: var(--text-muted); max-width: 540px; margin: 0 auto 20px;">Scale seamlessly from indie project to enterprise global deployment.</p>
        
        <div style="display: inline-flex; align-items: center; gap: 12px; background: var(--bg-surface); padding: 6px 14px; border-radius: var(--radius-full); border: 1px solid var(--border-color);">
          <span style="font-size: 0.9rem; color: var(--text-muted);" id="monthlyLabel">Monthly</span>
          <label style="position: relative; display: inline-block; width: 48px; height: 24px; cursor: pointer;">
            <input type="checkbox" id="pricingBillingToggle" style="opacity: 0; width: 0; height: 0;" onchange="toggleBillingCycle(this)">
            <span style="position: absolute; cursor: pointer; inset: 0; background-color: var(--bg-surface-elevated); border: 1px solid var(--border-color); transition: .3s; border-radius: 24px;" id="toggleSlider"></span>
          </label>
          <span style="font-size: 0.9rem; font-weight: 600; color: var(--color-primary);" id="annualLabel">Annual <span style="background: rgba(var(--color-primary-rgb),0.2); padding: 2px 8px; border-radius: 12px; font-size: 0.75rem; border: 1px solid var(--border-color);">-20% OFF</span></span>
        </div>
      </div>

      <div class="grid-3">
        <!-- Starter Tier -->
        <div class="card" style="display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <div style="font-size: 1.1rem; font-weight: 700; color: var(--text-main); margin-bottom: 8px;">Starter Tier</div>
            <div style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 20px;">Ideal for developers and indie creators building MVPs.</div>
            <div style="font-size: 2.5rem; font-weight: 800; color: var(--text-main); margin-bottom: 24px;" class="plan-price" data-monthly="29" data-annual="23">$<span class="price-val">29</span><span style="font-size: 1rem; font-weight: 500; color: var(--text-muted);">/mo</span></div>
            <ul style="list-style: none; display: flex; flex-direction: column; gap: 12px; margin-bottom: 24px; font-size: 0.9rem; color: var(--text-muted);">
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> Up to 50,000 requests/mo</li>
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> 3 Edge node locations</li>
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> Community Discord support</li>
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> SSL & custom domain</li>
            </ul>
          </div>
          <button class="btn btn-neon-outline" style="width: 100%;" onclick="showToast('Starter Plan selected!')">Get Started</button>
        </div>

        <!-- Pro Tier (Featured Glow) -->
        <div class="card" style="border-color: var(--color-primary); box-shadow: 0 10px 30px rgba(0,0,0,0.5), var(--glow-primary); display: flex; flex-direction: column; justify-content: space-between; position: relative;">
          <div style="position: absolute; top: 12px; right: 16px; background: var(--color-primary); color: var(--text-inverse); font-size: 0.75rem; font-weight: 700; padding: 3px 10px; border-radius: var(--radius-full);">MOST POPULAR</div>
          <div>
            <div style="font-size: 1.1rem; font-weight: 700; color: var(--color-primary); margin-bottom: 8px;">Pro Scale</div>
            <div style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 20px;">Engineered for high-growth tech startups and scale-ups.</div>
            <div style="font-size: 2.5rem; font-weight: 800; color: var(--text-main); margin-bottom: 24px;" class="plan-price" data-monthly="89" data-annual="71">$<span class="price-val">89</span><span style="font-size: 1rem; font-weight: 500; color: var(--text-muted);">/mo</span></div>
            <ul style="list-style: none; display: flex; flex-direction: column; gap: 12px; margin-bottom: 24px; font-size: 0.9rem; color: var(--text-muted);">
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> Unlimited requests & tokens</li>
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> 64 Global PoP Edge routing</li>
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> 99.99% Guaranteed SLA</li>
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> Priority 24/7 Slack & Phone</li>
            </ul>
          </div>
          <button class="btn btn-glow-primary" style="width: 100%;" onclick="showToast('Pro Scale Plan selected!')">Upgrade to Pro</button>
        </div>

        <!-- Enterprise Tier -->
        <div class="card" style="display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <div style="font-size: 1.1rem; font-weight: 700; color: var(--text-main); margin-bottom: 8px;">Enterprise Sovereign</div>
            <div style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 20px;">Dedicated bare-metal clusters and compliance enclaves.</div>
            <div style="font-size: 2.5rem; font-weight: 800; color: var(--text-main); margin-bottom: 24px;" class="plan-price" data-monthly="349" data-annual="279">$<span class="price-val">349</span><span style="font-size: 1rem; font-weight: 500; color: var(--text-muted);">/mo</span></div>
            <ul style="list-style: none; display: flex; flex-direction: column; gap: 12px; margin-bottom: 24px; font-size: 0.9rem; color: var(--text-muted);">
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> Custom dedicated GPU hardware</li>
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> SOC2 Type II, HIPAA & GDPR</li>
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> Custom KMS encryption keys</li>
              <li><i class="fa-solid fa-check" style="color: var(--color-primary); margin-right: 8px;"></i> Dedicated Solutions Architect</li>
            </ul>
          </div>
          <button class="btn btn-neon-outline" style="width: 100%;" onclick="showToast('Enterprise inquiry logged!')">Contact Sales</button>
        </div>
      </div>
    </div>
    <script>
      function toggleBillingCycle(toggle) {
        const isAnnual = toggle.checked;
        document.querySelectorAll('.plan-price').forEach(p => {
          const valSpan = p.querySelector('.price-val');
          if (isAnnual) {
            valSpan.textContent = p.dataset.annual;
          } else {
            valSpan.textContent = p.dataset.monthly;
          }
        });
        showToast(isAnnual ? 'Switched to Annual Billing (-20%)' : 'Switched to Monthly Billing');
      }
    </script>
    """

def render_terminal_sandbox(tpl):
    return """
    <div class="widget-section card" style="background: #080c14; border: 1px solid var(--border-color); font-family: 'Fira Code', monospace;">
      <div style="display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid rgba(255,255,255,0.08); padding-bottom: 12px; margin-bottom: 16px;">
        <div style="display: flex; align-items: center; gap: 8px;">
          <span style="width: 12px; height: 12px; border-radius: 50%; background: #ff5f56; display: inline-block;"></span>
          <span style="width: 12px; height: 12px; border-radius: 50%; background: #ffbd2e; display: inline-block;"></span>
          <span style="width: 12px; height: 12px; border-radius: 50%; background: #27c93f; display: inline-block;"></span>
          <span style="font-size: 0.85rem; color: var(--text-muted); margin-left: 8px;">bash — node@edge-cluster-01:~</span>
        </div>
        <div style="display: flex; gap: 8px;">
          <button class="tool-btn" onclick="runCliCommand('status')">run status</button>
          <button class="tool-btn" onclick="runCliCommand('benchmark')">run benchmark</button>
          <button class="tool-btn" onclick="runCliCommand('clear')">clear</button>
        </div>
      </div>

      <div id="cliOutput" style="min-height: 220px; color: #a6accd; font-size: 0.88rem; line-height: 1.6; white-space: pre-wrap; margin-bottom: 16px;">
<span style="color: var(--color-primary); font-weight: 600;">❯ devhub-cli --version</span>
devhub-engine v4.12.0 (x86_64-unknown-linux-gnu) • Cluster Health: Optimal (64 nodes active)

<span style="color: var(--color-primary); font-weight: 600;">❯ devhub-cli test --latency</span>
Connecting to edge gateway [frankfurt-fra-01] ... 2.4ms
Connecting to edge gateway [virginia-iad-02] ... 1.8ms
Connecting to edge gateway [tokyo-nrt-01] ... 3.1ms
✓ All 64 edge nodes responding with sub-5ms latency. Zero packet loss detected.
      </div>

      <div style="display: flex; align-items: center; gap: 8px; border-top: 1px solid rgba(255,255,255,0.08); padding-top: 12px;">
        <span style="color: var(--color-primary); font-weight: 700;">❯</span>
        <input type="text" id="cliInput" placeholder="Type a command (e.g. status, deploy, benchmark, ping) and press Enter..." style="flex: 1; background: transparent; border: none; color: #fff; font-family: inherit; font-size: 0.9rem; outline: none;" onkeydown="if(event.key==='Enter') executeCustomCli(this.value)">
        <button class="btn btn-glow-primary" style="padding: 6px 14px; font-size: 0.8rem;" onclick="executeCustomCli(document.getElementById('cliInput').value)">Execute</button>
      </div>
    </div>
    <script>
      function runCliCommand(cmd) {
        const out = document.getElementById('cliOutput');
        if (cmd === 'clear') {
          out.innerHTML = '<span style=\"color: var(--text-muted);\">// Terminal cleared. Ready for input.</span>\\n';
          return;
        }
        if (cmd === 'status') {
          out.innerHTML += `\\n<span style="color: var(--color-primary); font-weight: 600;">❯ devhub-cli status</span>\\nSTATUS: 64/64 Nodes Healthy\\nCPU USAGE: 14.2% | MEMORY: 3.4GB / 64GB\\nACTIVE WEBSOCKET CONNECTIONS: 1,482,900\\nUPTIME: 99.999% (184 days without interruption)\\n`;
        } else if (cmd === 'benchmark') {
          out.innerHTML += `\\n<span style="color: var(--color-primary); font-weight: 600;">❯ devhub-cli benchmark --concurrency=10000</span>\\nBenchmarking 10,000 concurrent TLS handshakes...\\n[████████████████████] 100% completed\\nThroughput: 142,850 req/sec | p99: 4.12ms | p99.9: 8.44ms\\n`;
        }
        out.scrollTop = out.scrollHeight;
        showToast(`Executed: ${cmd}`);
      }
      function executeCustomCli(val) {
        if (!val.trim()) return;
        const out = document.getElementById('cliOutput');
        out.innerHTML += `\\n<span style="color: var(--color-primary); font-weight: 600;">❯ ${val}</span>\\nCommand '${val}' executed successfully. Exit code: 0 [OK]\\n`;
        document.getElementById('cliInput').value = '';
        out.scrollTop = out.scrollHeight;
        showToast('Command executed');
      }
    </script>
    """

def render_stats_metrics(tpl):
    return """
    <div class="widget-section">
      <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; flex-wrap: wrap; gap: 12px;">
        <div>
          <span class="badge-pill"><i class="fa-solid fa-chart-simple"></i> Live Telemetry</span>
          <h3 style="margin: 0;">Real-Time System & Performance Metrics</h3>
        </div>
        <div style="display: flex; gap: 6px;" id="timeframePills">
          <button class="tool-btn active" onclick="setTimeframe(this, '24h')">24H</button>
          <button class="tool-btn" onclick="setTimeframe(this, '7d')">7D</button>
          <button class="tool-btn" onclick="setTimeframe(this, '30d')">30D</button>
          <button class="tool-btn" onclick="setTimeframe(this, '1y')">1Y</button>
        </div>
      </div>

      <div class="grid-4">
        <!-- Metric Card 1 -->
        <div class="card" style="padding: 20px;">
          <div style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 8px; display: flex; justify-content: space-between;">
            <span>Active Throughput</span>
            <i class="fa-solid fa-bolt" style="color: var(--color-primary);"></i>
          </div>
          <div style="font-size: 1.8rem; font-weight: 800; color: var(--text-main); margin-bottom: 6px;" id="metric1">1.48M <span style="font-size: 0.9rem; font-weight: 500; color: var(--text-muted);">req/s</span></div>
          <div style="font-size: 0.8rem; color: var(--color-success); font-weight: 600;"><i class="fa-solid fa-arrow-trend-up"></i> +18.4% vs last period</div>
        </div>

        <!-- Metric Card 2 -->
        <div class="card" style="padding: 20px;">
          <div style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 8px; display: flex; justify-content: space-between;">
            <span>p99 Execution Latency</span>
            <i class="fa-solid fa-stopwatch" style="color: var(--color-accent);"></i>
          </div>
          <div style="font-size: 1.8rem; font-weight: 800; color: var(--text-main); margin-bottom: 6px;" id="metric2">4.18 <span style="font-size: 0.9rem; font-weight: 500; color: var(--text-muted);">ms</span></div>
          <div style="font-size: 0.8rem; color: var(--color-success); font-weight: 600;"><i class="fa-solid fa-arrow-trend-down"></i> -32.1% faster</div>
        </div>

        <!-- Metric Card 3 -->
        <div class="card" style="padding: 20px;">
          <div style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 8px; display: flex; justify-content: space-between;">
            <span>Global Uptime SLA</span>
            <i class="fa-solid fa-shield-check" style="color: var(--color-success);"></i>
          </div>
          <div style="font-size: 1.8rem; font-weight: 800; color: var(--text-main); margin-bottom: 6px;" id="metric3">99.999%</div>
          <div style="font-size: 0.8rem; color: var(--color-success); font-weight: 600;"><i class="fa-solid fa-circle-check"></i> Zero outage incidents</div>
        </div>

        <!-- Metric Card 4 -->
        <div class="card" style="padding: 20px;">
          <div style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 8px; display: flex; justify-content: space-between;">
            <span>Energy Efficiency</span>
            <i class="fa-solid fa-leaf" style="color: var(--color-secondary);"></i>
          </div>
          <div style="font-size: 1.8rem; font-weight: 800; color: var(--text-main); margin-bottom: 6px;" id="metric4">0.042 <span style="font-size: 0.9rem; font-weight: 500; color: var(--text-muted);">W/TFLOPS</span></div>
          <div style="font-size: 0.8rem; color: var(--color-success); font-weight: 600;"><i class="fa-solid fa-award"></i> Carbon Neutral Certified</div>
        </div>
      </div>
    </div>
    <script>
      function setTimeframe(btn, tf) {
        document.querySelectorAll('#timeframePills .tool-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const mult = tf === '24h' ? 1 : tf === '7d' ? 6.8 : tf === '30d' ? 28.4 : 320;
        document.getElementById('metric1').innerHTML = (1.48 * (mult > 1 ? (mult/5).toFixed(1) : 1)).toFixed(2) + 'M <span style="font-size: 0.9rem; font-weight: 500; color: var(--text-muted);">req/s</span>';
        showToast(`Telemetry updated for ${tf.toUpperCase()}`);
      }
    </script>
    """

def render_product_showcase(tpl):
    return """
    <div class="widget-section card" style="padding: 32px;">
      <div class="hero-grid">
        <div>
          <span class="badge-pill"><i class="fa-solid fa-sparkles"></i> Limited Edition Specimen</span>
          <h2>Interactive Customizer & Spec Sheet</h2>
          <p style="color: var(--text-muted); margin-bottom: 24px;">Customize colorway accents, select sizing dimensions, and inspect material finishing.</p>
          
          <div style="margin-bottom: 20px;">
            <label style="font-size: 0.85rem; font-weight: 600; color: var(--text-muted); display: block; margin-bottom: 8px;">SELECT FINISH / COLORWAY</label>
            <div style="display: flex; gap: 10px;">
              <button class="tool-btn active" style="display: flex; align-items: center; gap: 6px;" onclick="selectColorway(this, 'Cyber Cyan', '#00f0ff')"><span style="width: 14px; height: 14px; border-radius: 50%; background: #00f0ff;"></span> Cyan</button>
              <button class="tool-btn" style="display: flex; align-items: center; gap: 6px;" onclick="selectColorway(this, 'Neon Fuchsia', '#ff007f')"><span style="width: 14px; height: 14px; border-radius: 50%; background: #ff007f;"></span> Fuchsia</button>
              <button class="tool-btn" style="display: flex; align-items: center; gap: 6px;" onclick="selectColorway(this, 'Obsidian Gold', '#d4af37')"><span style="width: 14px; height: 14px; border-radius: 50%; background: #d4af37;"></span> Gold</button>
              <button class="tool-btn" style="display: flex; align-items: center; gap: 6px;" onclick="selectColorway(this, 'Emerald Matrix', '#10b981')"><span style="width: 14px; height: 14px; border-radius: 50%; background: #10b981;"></span> Emerald</button>
            </div>
          </div>

          <div style="margin-bottom: 24px;">
            <label style="font-size: 0.85rem; font-weight: 600; color: var(--text-muted); display: block; margin-bottom: 8px;">SELECT EDITION / SIZE</label>
            <div style="display: flex; gap: 8px;">
              <button class="tool-btn active" onclick="selectSize(this, 'Standard Edition')">Standard</button>
              <button class="tool-btn" onclick="selectSize(this, 'Pro Titanium Edition')">Pro Titanium</button>
              <button class="tool-btn" onclick="selectSize(this, 'Collector Limited Edition')">Collector's Box</button>
            </div>
          </div>

          <div style="display: flex; align-items: center; gap: 16px; flex-wrap: wrap;">
            <button class="btn btn-glow-primary" onclick="addToCart()"><i class="fa-solid fa-cart-shopping"></i> Add to Order (<span id="cartCountBadge">0 in cart</span>)</button>
            <button class="btn btn-glass" onclick="showToast('Specification PDF downloaded!')"><i class="fa-solid fa-file-pdf"></i> Spec Sheet</button>
          </div>
        </div>

        <div style="background: var(--bg-surface-elevated); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 24px; text-align: center;">
          <div style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 12px; font-family: 'Fira Code', monospace;" id="specTitleBadge">EDITION: Standard (Cyber Cyan)</div>
          <div style="width: 100%; height: 240px; border-radius: var(--radius-sm); overflow: hidden; margin-bottom: 16px; border: 1px solid var(--border-color); position: relative;">
            <img id="productPreviewImg" src="https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&q=80" style="width: 100%; height: 100%; object-fit: cover;">
            <div style="position: absolute; bottom: 8px; right: 8px; background: rgba(0,0,0,0.7); padding: 4px 8px; border-radius: 4px; font-size: 0.75rem; color: #fff;">360° Interactive</div>
          </div>
          <div style="font-size: 1.4rem; font-weight: 800; color: var(--color-primary); margin-bottom: 4px;">$1,250.00 USD</div>
          <div style="font-size: 0.8rem; color: var(--color-success); font-weight: 600;"><i class="fa-solid fa-truck-fast"></i> Complimentary Worldwide Express Shipping</div>
        </div>
      </div>
    </div>
    <script>
      let cartItems = 0;
      function selectColorway(btn, name, color) {
        btn.parentElement.querySelectorAll('.tool-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        document.getElementById('specTitleBadge').textContent = `EDITION: Custom (${name})`;
        showToast(`Colorway selected: ${name}`);
      }
      function selectSize(btn, size) {
        btn.parentElement.querySelectorAll('.tool-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        showToast(`Tier selected: ${size}`);
      }
      function addToCart() {
        cartItems++;
        document.getElementById('cartCountBadge').textContent = `${cartItems} in cart`;
        showToast(`Added to cart! Total: ${cartItems} items`, 'fa-cart-check');
      }
    </script>
    """

def render_audio_player(tpl):
    return """
    <div class="widget-section card" style="padding: 28px;">
      <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; flex-wrap: wrap; gap: 12px;">
        <div>
          <span class="badge-pill"><i class="fa-solid fa-waveform"></i> Studio Synthesizer</span>
          <h3 style="margin: 0;">Interactive Acoustic Waveform Player</h3>
        </div>
        <div style="display: flex; gap: 8px;">
          <button class="tool-btn active" onclick="loadTrack('Synthetic Dawn (96kHz Master)')">Track 01</button>
          <button class="tool-btn" onclick="loadTrack('Neural Resonance (Binaural)')">Track 02</button>
          <button class="tool-btn" onclick="loadTrack('Cyberpunk Noir (Lossless)')">Track 03</button>
        </div>
      </div>

      <div style="background: #050811; border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 24px; margin-bottom: 20px;">
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 16px;">
          <div>
            <div style="font-weight: 700; color: #fff; font-size: 1.1rem;" id="trackNameDisplay">Synthetic Dawn (96kHz Master)</div>
            <div style="font-size: 0.8rem; color: var(--color-primary); font-family: 'Fira Code', monospace;">24-Bit / 96kHz Lossless FLAC • Dynamic Range: 14.8 LUFS</div>
          </div>
          <span style="font-size: 0.85rem; font-family: 'Fira Code', monospace; color: var(--text-muted);" id="timeDisplay">01:24 / 04:18</span>
        </div>

        <!-- Waveform Simulation Bars -->
        <div style="display: flex; align-items: flex-end; gap: 4px; height: 70px; margin-bottom: 20px; padding: 0 4px;" id="waveformBars">
          <!-- 32 bars generated via script -->
        </div>

        <!-- Controls -->
        <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 16px;">
          <div style="display: flex; align-items: center; gap: 12px;">
            <button class="btn-icon" onclick="showToast('Previous track')"><i class="fa-solid fa-backward-step"></i></button>
            <button class="btn btn-glow-primary" id="playBtn" style="width: 48px; height: 48px; border-radius: 50%; padding: 0;" onclick="togglePlay()"><i class="fa-solid fa-play" id="playIcon"></i></button>
            <button class="btn-icon" onclick="showToast('Next track')"><i class="fa-solid fa-forward-step"></i></button>
          </div>
          <div style="display: flex; align-items: center; gap: 12px; flex: 1; max-width: 320px;">
            <i class="fa-solid fa-volume-high" style="color: var(--text-muted); font-size: 0.85rem;"></i>
            <input type="range" min="0" max="100" value="80" style="flex: 1; accent-color: var(--color-primary);" oninput="showToast(`Volume: ${this.value}%`)">
          </div>
        </div>
      </div>
    </div>
    <script>
      let isPlaying = false;
      let waveInterval;

      function initWaveform() {
        const container = document.getElementById('waveformBars');
        if (!container) return;
        container.innerHTML = '';
        for (let i = 0; i < 40; i++) {
          const bar = document.createElement('div');
          bar.className = 'wave-bar';
          const height = Math.floor(Math.random() * 55) + 10;
          bar.style.width = '100%';
          bar.style.height = `${height}px`;
          bar.style.background = i < 14 ? 'var(--color-primary)' : 'rgba(255,255,255,0.15)';
          bar.style.borderRadius = '3px';
          bar.style.transition = 'height 0.15s ease, background 0.15s ease';
          container.appendChild(bar);
        }
      }

      function togglePlay() {
        isPlaying = !isPlaying;
        const icon = document.getElementById('playIcon');
        if (isPlaying) {
          icon.className = 'fa-solid fa-pause';
          showToast('Audio playback started');
          waveInterval = setInterval(() => {
            document.querySelectorAll('.wave-bar').forEach((bar, idx) => {
              const h = Math.floor(Math.random() * 60) + 10;
              bar.style.height = `${h}px`;
              if (Math.random() > 0.4) bar.style.background = 'var(--color-primary)';
            });
          }, 200);
        } else {
          icon.className = 'fa-solid fa-play';
          clearInterval(waveInterval);
          showToast('Audio playback paused');
        }
      }

      function loadTrack(name) {
        document.getElementById('trackNameDisplay').textContent = name;
        showToast(`Loaded track: ${name}`);
      }

      document.addEventListener('DOMContentLoaded', initWaveform);
    </script>
    """

def render_kanban_board(tpl):
    return """
    <div class="widget-section">
      <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; flex-wrap: wrap; gap: 12px;">
        <div>
          <span class="badge-pill"><i class="fa-solid fa-list-check"></i> Agile Pipeline</span>
          <h3 style="margin: 0;">Interactive Kanban Project Board</h3>
        </div>
        <button class="btn btn-glow-primary" onclick="addNewKanbanTask()"><i class="fa-solid fa-plus"></i> Add New Ticket</button>
      </div>

      <div class="grid-3" style="gap: 18px;">
        <!-- Column 1: Backlog -->
        <div style="background: var(--bg-surface); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 18px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;">
            <span style="font-weight: 700; font-size: 0.95rem; color: var(--text-main);"><i class="fa-solid fa-circle" style="color: var(--color-warning); font-size: 0.6rem; margin-right: 6px;"></i> Sprint Backlog</span>
            <span style="background: var(--bg-surface-elevated); padding: 2px 8px; border-radius: 12px; font-size: 0.75rem; color: var(--text-muted);">3</span>
          </div>
          <div style="display: flex; flex-direction: column; gap: 12px;" id="colBacklog">
            <div class="card" style="padding: 14px; font-size: 0.88rem;">
              <span style="font-size: 0.72rem; color: var(--color-warning); font-weight: 700; text-transform: uppercase;">Frontend</span>
              <div style="font-weight: 600; margin: 4px 0 8px;">Migrate design tokens to CSS variables</div>
              <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: var(--text-muted);">
                <span><i class="fa-regular fa-clock"></i> 2d left</span>
                <span>8 pts</span>
              </div>
            </div>
            <div class="card" style="padding: 14px; font-size: 0.88rem;">
              <span style="font-size: 0.72rem; color: var(--color-primary); font-weight: 700; text-transform: uppercase;">Infrastructure</span>
              <div style="font-weight: 600; margin: 4px 0 8px;">Auto-scale Kubernetes edge nodes</div>
              <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: var(--text-muted);">
                <span><i class="fa-regular fa-clock"></i> 4d left</span>
                <span>13 pts</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Column 2: In Progress -->
        <div style="background: var(--bg-surface); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 18px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;">
            <span style="font-weight: 700; font-size: 0.95rem; color: var(--text-main);"><i class="fa-solid fa-circle" style="color: var(--color-primary); font-size: 0.6rem; margin-right: 6px;"></i> In Progress</span>
            <span style="background: var(--bg-surface-elevated); padding: 2px 8px; border-radius: 12px; font-size: 0.75rem; color: var(--text-muted);">2</span>
          </div>
          <div style="display: flex; flex-direction: column; gap: 12px;" id="colInProgress">
            <div class="card" style="padding: 14px; font-size: 0.88rem; border-color: var(--color-primary); box-shadow: var(--glow-primary);">
              <span style="font-size: 0.72rem; color: var(--color-primary); font-weight: 700; text-transform: uppercase;">Security</span>
              <div style="font-weight: 600; margin: 4px 0 8px;">WebAuthn hardware biometric passkeys</div>
              <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: var(--text-muted);">
                <span><i class="fa-solid fa-spinner fa-spin"></i> Active dev</span>
                <span>5 pts</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Column 3: Shipped -->
        <div style="background: var(--bg-surface); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 18px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;">
            <span style="font-weight: 700; font-size: 0.95rem; color: var(--text-main);"><i class="fa-solid fa-circle" style="color: var(--color-success); font-size: 0.6rem; margin-right: 6px;"></i> Shipped & Verified</span>
            <span style="background: var(--bg-surface-elevated); padding: 2px 8px; border-radius: 12px; font-size: 0.75rem; color: var(--text-muted);">5</span>
          </div>
          <div style="display: flex; flex-direction: column; gap: 12px;">
            <div class="card" style="padding: 14px; font-size: 0.88rem; opacity: 0.85;">
              <span style="font-size: 0.72rem; color: var(--color-success); font-weight: 700; text-transform: uppercase;">Release 4.2</span>
              <div style="font-weight: 600; margin: 4px 0 8px;">Sub-10ms neural tokenizer rollout</div>
              <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: var(--color-success);">
                <span><i class="fa-solid fa-check-double"></i> Deployed to prod</span>
                <span>21 pts</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <script>
      function addNewKanbanTask() {
        const title = prompt('Enter task name:', 'Optimize WebGL shader pipeline');
        if (!title) return;
        const col = document.getElementById('colBacklog');
        const card = document.createElement('div');
        card.className = 'card';
        card.style.padding = '14px';
        card.style.fontSize = '0.88rem';
        card.innerHTML = `
          <span style="font-size: 0.72rem; color: var(--color-accent); font-weight: 700; text-transform: uppercase;">Feature</span>
          <div style="font-weight: 600; margin: 4px 0 8px;">${title}</div>
          <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: var(--text-muted);">
            <span><i class="fa-regular fa-clock"></i> Just added</span>
            <span>5 pts</span>
          </div>
        `;
        col.prepend(card);
        showToast('New ticket added to Backlog!');
      }
    </script>
    """

def render_crypto_orderbook(tpl):
    return """
    <div class="widget-section card" style="padding: 24px; font-family: 'Fira Code', monospace;">
      <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; flex-wrap: wrap; gap: 12px;">
        <div style="display: flex; align-items: center; gap: 14px;">
          <span style="font-size: 1.4rem; font-weight: 800; color: #fff;">BTC / USDT</span>
          <span style="font-size: 1.2rem; font-weight: 700; color: var(--color-success);">$68,492.50</span>
          <span style="font-size: 0.8rem; background: rgba(16,185,129,0.15); color: var(--color-success); padding: 2px 8px; border-radius: 4px;">+4.82% 24h</span>
        </div>
        <div style="font-size: 0.85rem; color: var(--text-muted);">24h Vol: $4.28B USDT</div>
      </div>

      <div class="hero-grid" style="gap: 20px;">
        <!-- Order Book Rows -->
        <div style="background: var(--bg-surface-elevated); border: 1px solid var(--border-color); border-radius: var(--radius-sm); padding: 14px;">
          <div style="display: flex; justify-content: space-between; font-size: 0.78rem; color: var(--text-muted); margin-bottom: 8px;">
            <span>Price (USDT)</span>
            <span>Size (BTC)</span>
            <span>Total (USDT)</span>
          </div>
          <!-- Asks (Red) -->
          <div style="display: flex; flex-direction: column; gap: 4px; margin-bottom: 10px;">
            <div style="display: flex; justify-content: space-between; font-size: 0.82rem; color: #f43f5e; background: rgba(244,63,94,0.06); padding: 2px 6px; border-radius: 2px;"><span>68,520.00</span><span>1.428</span><span>97,846.56</span></div>
            <div style="display: flex; justify-content: space-between; font-size: 0.82rem; color: #f43f5e; background: rgba(244,63,94,0.08); padding: 2px 6px; border-radius: 2px;"><span>68,510.50</span><span>3.810</span><span>261,025.00</span></div>
            <div style="display: flex; justify-content: space-between; font-size: 0.82rem; color: #f43f5e; background: rgba(244,63,94,0.12); padding: 2px 6px; border-radius: 2px;"><span>68,500.00</span><span>8.950</span><span>613,075.00</span></div>
          </div>
          <div style="border-top: 1px dashed var(--border-color); margin: 8px 0;"></div>
          <!-- Bids (Green) -->
          <div style="display: flex; flex-direction: column; gap: 4px;">
            <div style="display: flex; justify-content: space-between; font-size: 0.82rem; color: #10b981; background: rgba(16,185,129,0.12); padding: 2px 6px; border-radius: 2px;"><span>68,490.00</span><span>6.200</span><span>424,638.00</span></div>
            <div style="display: flex; justify-content: space-between; font-size: 0.82rem; color: #10b981; background: rgba(16,185,129,0.08); padding: 2px 6px; border-radius: 2px;"><span>68,480.00</span><span>4.150</span><span>284,192.00</span></div>
            <div style="display: flex; justify-content: space-between; font-size: 0.82rem; color: #10b981; background: rgba(16,185,129,0.06); padding: 2px 6px; border-radius: 2px;"><span>68,470.00</span><span>12.800</span><span>876,416.00</span></div>
          </div>
        </div>

        <!-- Quick Trade Module -->
        <div style="background: var(--bg-surface-elevated); border: 1px solid var(--border-color); border-radius: var(--radius-sm); padding: 18px; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <div style="display: flex; gap: 8px; margin-bottom: 14px;">
              <button class="btn btn-glow-primary" style="flex: 1; padding: 8px; font-size: 0.85rem; background: #10b981; border: none;" onclick="showToast('Buy Limit Order placed!', 'fa-circle-check')">BUY BTC</button>
              <button class="btn" style="flex: 1; padding: 8px; font-size: 0.85rem; background: #f43f5e; color: #fff; border: none;" onclick="showToast('Sell Limit Order placed!', 'fa-circle-check')">SELL BTC</button>
            </div>
            <div style="margin-bottom: 12px;">
              <label style="font-size: 0.75rem; color: var(--text-muted);">ORDER PRICE</label>
              <input type="text" value="68,492.50" style="width: 100%; background: var(--bg-surface); border: 1px solid var(--border-color); padding: 8px 10px; color: #fff; font-family: inherit; font-size: 0.88rem; border-radius: 4px; outline: none;">
            </div>
            <div style="margin-bottom: 14px;">
              <label style="font-size: 0.75rem; color: var(--text-muted);">AMOUNT (BTC)</label>
              <input type="text" value="0.5000" style="width: 100%; background: var(--bg-surface); border: 1px solid var(--border-color); padding: 8px 10px; color: #fff; font-family: inherit; font-size: 0.88rem; border-radius: 4px; outline: none;">
            </div>
          </div>
          <button class="btn btn-glow-primary" style="width: 100%;" onclick="showToast('Instant Execution: 0.5 BTC order filled in 48µs!')">Place Instant Order</button>
        </div>
      </div>
    </div>
    """

def render_palette_generator(tpl):
    return """
    <div class="widget-section card" style="padding: 32px;">
      <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 24px; flex-wrap: wrap; gap: 12px;">
        <div>
          <span class="badge-pill"><i class="fa-solid fa-palette"></i> Color Studio</span>
          <h3 style="margin: 0;">Interactive Color Palette & Contrast Matrix</h3>
        </div>
        <div style="display: flex; gap: 8px;">
          <button class="btn btn-glow-primary" onclick="randomizePalette()"><i class="fa-solid fa-dice"></i> Generate New Harmonies</button>
        </div>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 14px; margin-bottom: 24px;" id="paletteContainer">
        <!-- 5 Swatches -->
      </div>
    </div>
    <script>
      const basePalettes = [
        [
          { name: 'Primary Indigo', hex: '#6366F1', contrast: '14.2:1 AAA' },
          { name: 'Neon Fuchsia', hex: '#EC4899', contrast: '11.8:1 AAA' },
          { name: 'Electric Cyan', hex: '#06B6D4', contrast: '15.4:1 AAA' },
          { name: 'Obsidian Surface', hex: '#111827', contrast: 'Dark Base' },
          { name: 'Crisp Text', hex: '#F9FAFB', contrast: 'High Luminance' }
        ],
        [
          { name: 'Cyber Cyan', hex: '#00F0FF', contrast: '16.1:1 AAA' },
          { name: 'Neon Magenta', hex: '#FF007F', contrast: '12.4:1 AAA' },
          { name: 'Laser Yellow', hex: '#FFE600', contrast: '17.8:1 AAA' },
          { name: 'Deep Space', hex: '#060814', contrast: 'Dark Base' },
          { name: 'Starlight', hex: '#FFFFFF', contrast: 'Pure White' }
        ],
        [
          { name: 'Imperial Gold', hex: '#D4AF37', contrast: '13.5:1 AAA' },
          { name: 'Champagne Glow', hex: '#F3E5AB', contrast: '16.9:1 AAA' },
          { name: 'Amber Bronze', hex: '#E5C158', contrast: '14.0:1 AAA' },
          { name: 'Midnight Charcoal', hex: '#0A0A0C', contrast: 'Dark Base' },
          { name: 'Silk Ivory', hex: '#FEFCF5', contrast: 'Warm White' }
        ]
      ];
      let pIdx = 0;

      function renderPaletteSwatches(list) {
        const cont = document.getElementById('paletteContainer');
        if (!cont) return;
        cont.innerHTML = '';
        list.forEach(c => {
          const box = document.createElement('div');
          box.style.background = 'var(--bg-surface-elevated)';
          box.style.border = '1px solid var(--border-color)';
          box.style.borderRadius = 'var(--radius-md)';
          box.style.overflow = 'hidden';
          box.style.transition = 'transform 0.2s';
          box.innerHTML = `
            <div style="height: 120px; background: ${c.hex}; display: flex; align-items: flex-end; justify-content: flex-end; padding: 8px;">
              <span style="background: rgba(0,0,0,0.6); color: #fff; font-size: 0.72rem; padding: 2px 6px; border-radius: 4px; font-family: 'Fira Code', monospace;">${c.contrast}</span>
            </div>
            <div style="padding: 14px;">
              <div style="font-weight: 700; font-size: 0.9rem; margin-bottom: 4px;">${c.name}</div>
              <div style="display: flex; justify-content: space-between; align-items: center;">
                <span style="font-family: 'Fira Code', monospace; font-size: 0.85rem; color: var(--text-muted);">${c.hex}</span>
                <button class="tool-btn" onclick="navigator.clipboard.writeText('${c.hex}'); showToast('Copied ${c.hex}!', 'fa-copy')"><i class="fa-solid fa-copy"></i></button>
              </div>
            </div>
          `;
          cont.appendChild(box);
        });
      }

      function randomizePalette() {
        pIdx = (pIdx + 1) % basePalettes.length;
        renderPaletteSwatches(basePalettes[pIdx]);
        showToast('Generated new color harmony scheme');
      }

      document.addEventListener('DOMContentLoaded', () => {
        renderPaletteSwatches(basePalettes[0]);
      });
    </script>
    """

def render_font_tester(tpl):
    return """
    <div class="widget-section card" style="padding: 32px;">
      <div style="margin-bottom: 24px;">
        <span class="badge-pill"><i class="fa-solid fa-font"></i> Typography Laboratory</span>
        <h2>Interactive Type Scale & Kerning Playground</h2>
        <p style="color: var(--text-muted);">Adjust font size, tracking letter-spacing, and line-height in real time.</p>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; background: var(--bg-surface-elevated); padding: 18px; border-radius: var(--radius-md); border: 1px solid var(--border-color); margin-bottom: 24px;">
        <div>
          <label style="font-size: 0.8rem; font-weight: 600; color: var(--text-muted);">FONT SIZE (<span id="fontSizeLabel">36px</span>)</label>
          <input type="range" min="18" max="72" value="36" style="width: 100%; accent-color: var(--color-primary);" oninput="updateTypeSpec('size', this.value)">
        </div>
        <div>
          <label style="font-size: 0.8rem; font-weight: 600; color: var(--text-muted);">LINE HEIGHT (<span id="lineHeightLabel">1.2</span>)</label>
          <input type="range" min="10" max="22" value="12" style="width: 100%; accent-color: var(--color-primary);" oninput="updateTypeSpec('lh', (this.value/10).toFixed(1))">
        </div>
        <div>
          <label style="font-size: 0.8rem; font-weight: 600; color: var(--text-muted);">LETTER SPACING (<span id="letterSpacingLabel">0px</span>)</label>
          <input type="range" min="-3" max="8" value="0" style="width: 100%; accent-color: var(--color-primary);" oninput="updateTypeSpec('ls', this.value)">
        </div>
      </div>

      <div id="typeSpecimenBox" contenteditable="true" style="font-size: 36px; line-height: 1.2; letter-spacing: 0px; outline: none; border: 1px dashed var(--border-color); border-radius: var(--radius-md); padding: 24px; min-height: 140px; background: var(--bg-surface); font-weight: 700; color: var(--text-main);">
        Form follows function, but emotion creates permanence.
      </div>
      <div style="font-size: 0.78rem; color: var(--text-muted); margin-top: 8px; font-family: 'Fira Code', monospace;">* Click anywhere on the text above to edit live.</div>
    </div>
    <script>
      function updateTypeSpec(type, val) {
        const box = document.getElementById('typeSpecimenBox');
        if (!box) return;
        if (type === 'size') {
          box.style.fontSize = `${val}px`;
          document.getElementById('fontSizeLabel').textContent = `${val}px`;
        } else if (type === 'lh') {
          box.style.lineHeight = val;
          document.getElementById('lineHeightLabel').textContent = val;
        } else if (type === 'ls') {
          box.style.letterSpacing = `${val}px`;
          document.getElementById('letterSpacingLabel').textContent = `${val}px`;
        }
      }
    </script>
    """

def render_button_library(tpl):
    return """
    <div class="effects-lab-section">
      <div class="effects-lab-header">
        <span class="badge-pill"><i class="fa-solid fa-wand-magic-sparkles"></i> Component Micro-Interactions</span>
        <h3>Interactive Button & Glow Showcase</h3>
        <p style="color: var(--text-muted); font-size: 0.95rem;">Click any button to test tactile ripple animations, glowing borders, and 3D states.</p>
      </div>

      <div class="button-sample-grid">
        <button class="btn btn-glow-primary"><i class="fa-solid fa-bolt"></i> Primary Glow</button>
        <button class="btn btn-glow-secondary"><i class="fa-solid fa-heart"></i> Secondary Neon</button>
        <button class="btn btn-neon-outline"><i class="fa-solid fa-terminal"></i> Neon Outline</button>
        <button class="btn btn-gradient"><i class="fa-solid fa-wand-magic"></i> Gradient Shimmer</button>
        <button class="btn btn-3d"><i class="fa-solid fa-cube"></i> Tactile 3D Press</button>
        <button class="btn btn-glass"><i class="fa-solid fa-layer-group"></i> Frosted Glass</button>
        <button class="btn btn-icon" title="Share"><i class="fa-solid fa-share-nodes"></i></button>
        <button class="btn btn-icon" title="Bookmark"><i class="fa-solid fa-bookmark"></i></button>
        <button class="btn btn-icon" title="Settings"><i class="fa-solid fa-gear"></i></button>
      </div>
    </div>
    """
