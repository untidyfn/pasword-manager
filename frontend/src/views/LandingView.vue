<template>
  <!-- Bootstrap Flexbox to center everything vertically and horizontally -->
  <div class="d-flex align-items-center justify-content-center min-vh-100 bg-light">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-lg-8 col-xl-7 text-center">

          <!-- Headline -->
          <h1 class="display-3 fw-bold text-dark mb-4 custom-headline">
            Your passwords. Your keys. No one else's.
          </h1>
          
          <!-- Sub-headline -->
          <p class="lead text-muted mb-5">
            Experience true zero-knowledge security. Your data is encrypted locally 
            in your browser before it ever reaches our servers. We can't see your 
            passwords, and neither can anyone else.
          </p>

          <!-- CTA Buttons -->
          <div class="d-flex justify-content-center gap-3 flex-column flex-sm-row">
            <router-link to="/register" class="btn btn-custom-primary btn-lg px-4">
              <b>Get Started</b>
            </router-link>
            
            <router-link to="/login" class="btn btn-custom-outline btn-lg px-4">
              <b>Log In</b>
            </router-link>
          </div>

        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
// No JavaScript logic needed!
</script>

<style scoped>
/* 
  We use Bootstrap for layout, but keep custom CSS for your exact brand colors 
  and the premium hover effects. 
*/

.custom-headline {
  color: #1a1a1a;
  line-height: 1.2;
}

/* Primary Button (Your exact blue) */
.btn-custom-primary {
  background-color: #2563eb;
  border-color: #2563eb;
  color: white;
  transition: all 0.2s ease-in-out;
}
.btn-custom-primary:hover {
  background-color: #1d4ed8;
  border-color: #1d4ed8;
  transform: translateY(-3px); /* The signature lift */
  color: white;
}

/* Outline Button */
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
</style>