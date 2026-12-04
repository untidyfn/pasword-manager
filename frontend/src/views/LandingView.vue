<template>
  <div class="d-flex flex-column min-vh-100">

    <main class="flex-grow-1">

      <div class="d-flex align-items-center justify-content-center py-5 bg-light" style="min-height: 85vh;">
        <div class="container">
          <div class="row justify-content-center">
            <div class="col-lg-8 col-xl-7 text-center">
              <h1 class="display-3 fw-bold text-dark mb-4 custom-headline">
                Your passwords. Your keys. No one else's.
              </h1>
              <p class="lead text-muted mb-5">
                Experience true zero-knowledge security. Your data is encrypted locally 
                in your browser before it ever reaches our servers. We can't see your 
                passwords, and neither can anyone else.
              </p>
              <div class="d-flex justify-content-center gap-3 flex-column flex-sm-row">
                <router-link to="/register" class="btn btn-custom-primary btn-lg px-4">
                  Get Started
                </router-link>
                <router-link to="/login" class="btn btn-custom-outline btn-lg px-4">
                  Log In
                </router-link>
              </div>
            </div>
          </div>
        </div>
      </div>

      <section class="py-5 bg-white">
        <div class="container">
          <div class="text-center mb-5">
            <h2 class="fw-bold text-dark">Why choose our Vault?</h2>
            <p class="text-muted lead">Built for security, designed for simplicity.</p>
          </div>

          <div class="row g-4">
            <div 
              v-for="feature in features" 
              :key="feature.title" 
              class="col-12 col-md-6 col-lg-3"
            >
              <div class="feature-card h-100 p-4">
                <i :class="['bi', feature.icon, 'feature-icon']"></i>
                <h3 class="h5 fw-bold mt-3 mb-2">{{ feature.title }}</h3>
                <p class="text-muted mb-0">{{ feature.desc }}</p>
              </div>
            </div>
          </div>
        </div>
      </section>

    </main>

    <footer class="bg-dark text-light py-4 mt-auto">
      <div class="container">
        <div class="row align-items-center">
          
          <!-- Copyright -->
          <div class="col-md-6 text-center text-md-start mb-3 mb-md-0">
            <p class="mb-0 small copyright">&copy; 2026 Password Manager. All rights reserved.</p>
          </div>
          
          <!-- Links -->
          <div class="col-md-6 text-center text-md-end">
            <a href="#" class="footer-link me-3">Privacy Policy</a>
            <a href="#" class="footer-link">Terms of Service</a>
          </div>

        </div>
      </div>
    </footer>

  </div>
</template>

<script setup>
const features = [
  { 
    icon: 'bi-shield-lock-fill', 
    title: 'Zero-Knowledge Encryption', 
    desc: 'Your data is encrypted locally in your browser. We never see your passwords.' 
  },
  { 
    icon: 'bi-devices', 
    title: 'Cross-Device Sync', 
    desc: 'Access your secure vault from any device, anywhere in the world, instantly.' 
  },
  { 
    icon: 'bi-fingerprint', 
    title: 'Biometric Login', 
    desc: 'Unlock your vault securely and instantly using FaceID, TouchID, or Windows Hello.' 
  },
  { 
    icon: 'bi-folder2-open', 
    title: 'Smart Organization', 
    desc: 'Group passwords with custom folders, tags, and secure notes for easy access.' 
  }
]
</script>

<style scoped>
.custom-headline {
  color: #1a1a1a;
  line-height: 1.2;
}

.btn-custom-primary {
  background-color: #2563eb;
  border-color: #2563eb;
  color: white;
  transition: all 0.2s ease-in-out;
}
.btn-custom-primary:hover {
  background-color: #1d4ed8;
  border-color: #1d4ed8;
  transform: translateY(-3px);
  color: white;
}

.btn-custom-outline {
  background-color: transparent;
  border-color: #2563eb;
  color: #2563eb;
  transition: all 0.2s ease-in-out;
}
.btn-custom-outline:hover {
  background-color: #2563eb;
  border-color: #2563eb;
  color: white;
  transform: translateY(-3px);
}

.feature-card {
  background-color: #ffffff;
  border-radius: 12px;
  border: 1px solid #e9ecef;
  transition: all 0.3s ease-in-out;
}

.feature-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
  border-color: #2563eb;
}

.feature-icon {
  font-size: 2.5rem;
  color: #2563eb;
}

.footer-link {
  color: rgba(255, 255, 255, 0.75);
  text-decoration: underline;
  text-underline-offset: 4px;
  text-decoration-thickness: 1px;
  transition: all 0.2s ease-in-out;
}

.footer-link:hover {
  color: #ffffff;
  text-decoration-thickness: 2px;
  transform: translateY(-1px);
}

.footer-link:active {
  color: rgba(255, 255, 255, 0.5);
  transform: translateY(1px);
  text-decoration-thickness: 1px;
}

.copyright {
  color: rgba(255, 255, 255, 0.75);
}
</style>