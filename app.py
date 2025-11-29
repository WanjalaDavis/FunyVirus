import streamlit as st
import time
import random

# Page configuration for mobile responsiveness
st.set_page_config(
    page_title="System Security",
    page_icon="📱",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# RESPONSIVE MOBILE CSS
st.markdown("""
<style>
    /* Base responsive styles */
    .stApp {
        background: #000 !important;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        max-width: 100% !important;
        overflow-x: hidden !important;
    }
    
    /* Main container responsiveness */
    .main-container {
        width: 100vw;
        height: 100vh;
        position: relative;
        overflow: hidden;
    }
    
    /* Responsive iPhone status bar */
    .iphone-status-bar {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        background: #000;
        color: white;
        padding: 8px 15px;
        font-size: clamp(12px, 4vw, 16px);
        font-weight: bold;
        z-index: 10002;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid #333;
        box-sizing: border-box;
    }
    
    .status-left, .status-right {
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    /* Responsive Android navigation */
    .android-nav {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background: rgba(0,0,0,0.95);
        padding: 12px 10px;
        display: flex;
        justify-content: space-around;
        z-index: 10002;
        border-top: 1px solid #333;
        box-sizing: border-box;
    }
    
    .nav-button {
        background: rgba(255,255,255,0.1);
        border: none;
        border-radius: 50%;
        width: clamp(40px, 12vw, 60px);
        height: clamp(40px, 12vw, 60px);
        color: white;
        font-size: clamp(16px, 5vw, 24px);
        display: flex;
        align-items: center;
        justify-content: center;
    }
    
    /* Responsive mobile popups */
    .mobile-popup {
        position: fixed;
        background: white;
        border-radius: clamp(12px, 3vw, 20px);
        box-shadow: 0 10px 40px rgba(255,0,0,0.5);
        z-index: 10001;
        width: 90vw;
        max-width: 400px;
        left: 50%;
        transform: translateX(-50%);
        pointer-events: auto;
        animation: mobileShake 0.8s infinite;
    }
    
    .popup-header {
        background: linear-gradient(45deg, #ff4444, #cc0000);
        color: white;
        padding: clamp(12px, 3vw, 16px) clamp(15px, 4vw, 20px);
        font-weight: bold;
        border-radius: clamp(12px, 3vw, 20px) clamp(12px, 3vw, 20px) 0 0;
        font-size: clamp(14px, 4vw, 18px);
        text-align: center;
    }
    
    .popup-content {
        padding: clamp(15px, 4vw, 20px);
        background: white;
        border-radius: 0 0 clamp(12px, 3vw, 20px) clamp(12px, 3vw, 20px);
        font-size: clamp(12px, 3.5vw, 16px);
        line-height: 1.4;
    }
    
    /* System alert style */
    .system-alert {
        background: linear-gradient(45deg, #ff9800, #f57c00);
    }
    
    .system-alert .popup-header {
        background: linear-gradient(45deg, #ff9800, #f57c00);
    }
    
    /* Battery animation */
    @keyframes lowBattery {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.3; }
    }
    
    .low-battery {
        animation: lowBattery 1s infinite;
        color: #ff4444 !important;
    }
    
    /* Mobile shake animation */
    @keyframes mobileShake {
        0%, 100% { transform: translateX(-50%) translateY(0) rotate(0); }
        25% { transform: translateX(-50%) translateY(-2px) rotate(-0.3deg); }
        75% { transform: translateX(-50%) translateY(2px) rotate(0.3deg); }
    }
    
    /* Responsive app grid */
    .app-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: clamp(10px, 3vw, 20px);
        padding: 80px 5vw 100px 5vw;
        width: 100%;
        box-sizing: border-box;
    }
    
    .app-icon {
        background: rgba(255,255,255,0.1);
        border-radius: clamp(10px, 3vw, 15px);
        padding: clamp(10px, 3vw, 15px);
        text-align: center;
        color: white;
        font-size: clamp(10px, 2.5vw, 14px);
        aspect-ratio: 1;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    
    .app-icon i {
        font-size: clamp(20px, 6vw, 28px);
        margin-bottom: 5px;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden !important;}
    footer {visibility: hidden !important;}
    header {visibility: hidden !important;}
    .stDeployButton {visibility: hidden !important;}
    
    /* Mobile notifications */
    .notification {
        position: fixed;
        top: 60px;
        right: 10px;
        background: #333;
        color: white;
        padding: clamp(10px, 3vw, 15px);
        border-radius: clamp(8px, 2vw, 12px);
        z-index: 10003;
        max-width: 80vw;
        animation: slideIn 0.3s ease-out;
        font-size: clamp(12px, 3.5vw, 14px);
    }
    
    @keyframes slideIn {
        from { transform: translateX(100%); }
        to { transform: translateX(0); }
    }
    
    /* Emergency overlay */
    .emergency-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(45deg, #ff0000, #cc0000);
        z-index: 10000;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        color: white;
        text-align: center;
        padding: 5vw;
        box-sizing: border-box;
    }
    
    /* Responsive buttons */
    .mobile-button {
        background: linear-gradient(45deg, #007AFF, #0056CC);
        color: white;
        border: none;
        border-radius: clamp(20px, 6vw, 30px);
        padding: clamp(12px, 4vw, 16px) clamp(20px, 6vw, 30px);
        font-size: clamp(14px, 4vw, 18px);
        font-weight: bold;
        margin: 10px;
        width: 80%;
        max-width: 300px;
        cursor: pointer;
    }
    
    .danger-button {
        background: linear-gradient(45deg, #FF3B30, #CC0000);
    }
    
    /* Progress bar responsiveness */
    .progress-container {
        width: 80%;
        max-width: 300px;
        background: rgba(255,255,255,0.2);
        border-radius: 10px;
        margin: 20px 0;
        height: clamp(15px, 4vw, 20px);
    }
    
    .progress-bar {
        height: 100%;
        background: white;
        border-radius: 10px;
        transition: width 0.3s ease;
    }
    
    /* Text responsiveness */
    .responsive-text {
        font-size: clamp(14px, 4vw, 18px);
        line-height: 1.4;
    }
    
    .responsive-title {
        font-size: clamp(18px, 6vw, 24px);
        margin-bottom: clamp(10px, 3vw, 15px);
    }
    
    /* Media queries for extra small devices */
    @media (max-width: 320px) {
        .app-grid {
            grid-template-columns: repeat(3, 1fr);
            gap: 8px;
        }
        
        .mobile-popup {
            width: 95vw;
        }
    }
    
    @media (max-height: 600px) {
        .emergency-overlay {
            padding: 10px;
            justify-content: flex-start;
            padding-top: 20vh;
        }
    }
    
    /* Landscape orientation support */
    @media (orientation: landscape) and (max-height: 500px) {
        .iphone-status-bar {
            padding: 5px 15px;
            font-size: 12px;
        }
        
        .android-nav {
            padding: 8px 10px;
        }
        
        .nav-button {
            width: 35px;
            height: 35px;
            font-size: 14px;
        }
        
        .emergency-overlay {
            padding-top: 10vh;
        }
    }
</style>
""", unsafe_allow_html=True)

def create_iphone_status_bar():
    """Create responsive iPhone status bar"""
    st.markdown("""
    <div class="iphone-status-bar">
        <div class="status-left">
            <span>📶</span>
            <span>5G</span>
            <span>🔒</span>
        </div>
        <div class="status-right">
            <span>📱</span>
            <span>🔋</span>
            <span id="battery">84%</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def create_android_navigation():
    """Create responsive Android navigation"""
    st.markdown("""
    <div class="android-nav">
        <button class="nav-button">◀</button>
        <button class="nav-button">🏠</button>
        <button class="nav-button">□</button>
    </div>
    """, unsafe_allow_html=True)

def create_mobile_popup(title, content, top="20%", height="auto"):
    """Create responsive mobile popup"""
    popup_html = f"""
    <div class="mobile-popup" style="top: {top}; height: {height};">
        <div class="popup-header">{title}</div>
        <div class="popup-content">{content}</div>
    </div>
    """
    st.markdown(popup_html, unsafe_allow_html=True)

def create_system_popup(title, content, top="30%", height="auto"):
    """Create responsive system popup"""
    popup_html = f"""
    <div class="mobile-popup system-alert" style="top: {top}; height: {height};">
        <div class="popup-header">{title}</div>
        <div class="popup-content">{content}</div>
    </div>
    """
    st.markdown(popup_html, unsafe_allow_html=True)

def create_mobile_notification(message, delay=0):
    """Create mobile notification"""
    time.sleep(delay)
    st.markdown(f"""
    <div class="notification">
        <strong>System Alert</strong><br>
        {message}
    </div>
    """, unsafe_allow_html=True)
    time.sleep(2)

def create_fake_homescreen():
    """Create responsive fake homescreen"""
    apps = [
        {"icon": "📱", "name": "Phone"},
        {"icon": "💬", "name": "Messages"},
        {"icon": "📧", "name": "Mail"},
        {"icon": "🌐", "name": "Browser"},
        {"icon": "📷", "name": "Camera"},
        {"icon": "🖼️", "name": "Photos"},
        {"icon": "⚙️", "name": "Settings"},
        {"icon": "🛡️", "name": "Security"}
    ]
    
    app_grid = "<div class='app-grid'>"
    for app in apps:
        app_grid += f"""
        <div class='app-icon'>
            <i>{app['icon']}</i>
            <span>{app['name']}</span>
        </div>
        """
    app_grid += "</div>"
    
    st.markdown(app_grid, unsafe_allow_html=True)

def simulate_mobile_virus_attack():
    # Create mobile UI elements
    create_iphone_status_bar()
    create_android_navigation()
    
    # Show fake homescreen briefly
    create_fake_homescreen()
    time.sleep(2)
    
    # Phase 1: System notifications
    create_mobile_notification("Security scan recommended", 1)
    create_mobile_notification("Multiple threats detected", 1)
    create_mobile_notification("Emergency action required", 1)
    
    # Phase 2: Battery drain simulation
    st.markdown("""
    <script>
        // Simulate battery drain
        let battery = 84;
        const batteryElement = document.getElementById('battery');
        const drainInterval = setInterval(() => {
            battery -= 1;
            if (batteryElement) {
                batteryElement.textContent = battery + '%';
                if (battery <= 20) {
                    batteryElement.classList.add('low-battery');
                }
                if (battery <= 0) {
                    clearInterval(drainInterval);
                }
            }
        }, 500);
    </script>
    """, unsafe_allow_html=True)
    
    # Phase 3: Emergency popups
    emergency_popups = [
        {
            "title": "🚨 CRITICAL SYSTEM ALERT",
            "content": """
            <div style="text-align: center;">
                <h3 style="color: #ff4444; font-size: clamp(16px, 4vw, 20px);">MOBILE SECURITY BREACH</h3>
                <p style="font-size: clamp(12px, 3.5vw, 14px);">Your device has been compromised by advanced malware!</p>
                <div style="background: #ffe6e6; padding: 12px; border-radius: 8px; margin: 12px 0; font-size: clamp(11px, 3vw, 13px);">
                    <strong>Threats Detected:</strong><br>
                    • Trojan.AndroidOS.KenyanVirus<br>
                    • Data Theft Malware<br>
                    • System Hijacker
                </div>
            </div>
            """,
            "top": "15%",
            "height": "auto"
        },
        {
            "title": "⚠️ BATTERY CRITICAL",
            "content": """
            <div style="text-align: center;">
                <h3 style="color: #ff9800; font-size: clamp(16px, 4vw, 20px);">RAPID BATTERY DRAIN</h3>
                <p style="font-size: clamp(12px, 3.5vw, 14px);">Malware is consuming excessive power!</p>
                <div style="font-size: clamp(36px, 10vw, 48px); margin: 15px 0;">🔋❌</div>
                <p style="font-size: clamp(12px, 3.5vw, 14px);">Device may shut down unexpectedly</p>
            </div>
            """,
            "top": "60%",
            "height": "auto"
        }
    ]
    
    for popup in emergency_popups:
        create_mobile_popup(popup["title"], popup["content"], popup["top"], popup["height"])
        time.sleep(2)
    
    # Phase 4: Fake emergency scan
    st.markdown("""
    <div class="emergency-overlay">
        <div style="font-size: clamp(48px, 12vw, 72px); margin-bottom: 20px;">🛡️</div>
        <h1 class="responsive-title">EMERGENCY SECURITY SCAN</h1>
        <p class="responsive-text">Scanning mobile device for threats...</p>
        <div class="progress-container">
            <div id="scanProgress" class="progress-bar" style="width: 0%;"></div>
        </div>
        <p id="scanStatus" class="responsive-text">Initializing scan...</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Animated scan progress
    scan_phases = [
        (20, "Checking system apps..."),
        (40, "Scanning permissions..."),
        (60, "Analyzing network traffic..."),
        (80, "Detecting malware signatures..."),
        (95, "CRITICAL THREATS CONFIRMED!"),
        (100, "SECURITY BREACH COMPLETE!")
    ]
    
    for progress, status in scan_phases:
        st.markdown(f"""
        <script>
            document.getElementById('scanProgress').style.width = '{progress}%';
            document.getElementById('scanStatus').textContent = '{status}';
        </script>
        """, unsafe_allow_html=True)
        time.sleep(1.5)
    
    time.sleep(2)
    
    # Phase 5: The big reveal - Kenyan virus message
    st.markdown("""
    <div class="emergency-overlay" style="background: linear-gradient(45deg, #009900, #006600);">
        <div style="font-size: clamp(48px, 12vw, 72px); margin-bottom: 20px;">🇰🇪</div>
        <h1 class="responsive-title">KENYAN VIRUS ALERT! 😂</h1>
        
        <div style="background: rgba(255,255,255,0.9); padding: 20px; border-radius: 15px; margin: 20px 0; color: #000; max-width: 90vw;">
            <p class="responsive-text" style="line-height: 1.5;">
                <strong>Hi! I'm a Kenyan virus...</strong><br><br>
                But because of poor technology,<br>
                I'm not able to harm your device.<br><br>
                So be kind and do it yourself!<br>
                Please send me back to the sender! 📱
            </p>
        </div>
        
        <p style="font-size: clamp(12px, 3vw, 14px); margin-top: 20px;">
            🔒 Your phone is completely safe!<br>
            This was just a harmless prank!
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Final close button - Streamlit's native button is already responsive
    st.markdown("<br><br><br><br><br><br><br><br><br>", unsafe_allow_html=True)
    if st.button("📱 TAP TO RESTORE PHONE & LAUGH! 😄", 
                use_container_width=True, 
                type="primary",
                key="mobile_close"):
        st.balloons()
        st.success("""
        ## 📱 MOBILE PRANK SUCCESSFUL! 🎉
        
        **Your friend's phone was NEVER in danger!**
        
        **Features included:**
        - 📶 Fake Status Bar
        - 🔋 Battery Drain Animation  
        - 📲 Mobile Notifications
        - 🚨 Emergency Popups
        - 🇰🇪 Kenyan Virus Message
        
        **Share responsibly with friends who appreciate humor!**
        """)

def main():
    # Add main container
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    # Initial mobile loading
    with st.spinner("📱 Loading Mobile Security Protocol..."):
        time.sleep(3)
    
    # Start mobile virus simulation
    simulate_mobile_virus_attack()
    
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()