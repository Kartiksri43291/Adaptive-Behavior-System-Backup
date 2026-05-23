import React, { useEffect, useState } from 'react';


const rotatingMessages = [
  'Recommendations evolving with your interests',
  'Behavior-aware product discovery',
  'Personalized picks powered by semantic understanding',
];

const Hero = () => {
  const [messageIndex, setMessageIndex] = useState(0);



  // =========================================================
  // Rotating hero messaging
  // =========================================================

  useEffect(() => {
    const interval = setInterval(() => {
      setMessageIndex((prev) => (prev + 1) % rotatingMessages.length);
    }, 4500);

    return () => clearInterval(interval);
  }, []);


  return (
    <section
      className="
        relative
        overflow-hidden
        transition-colors
        duration-500
        bg-gradient-to-r
        from-indigo-100
        to-purple-100
      "
    >
      

      <div
        className="
          container-custom
          min-h-[500px]
          md:min-h-[600px]
          flex
          items-center
          py-20
        "
      >
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 items-center">

          {/* ========================================================= */}
          {/* Left Content */}
          {/* ========================================================= */}

          <div className="animate-fade-in">

            <h1
              className="
                text-4xl
                md:text-5xl
                lg:text-6xl
                font-bold
                mb-6
                tracking-tight
                text-slate-900
              "
            >
              Discover Products
              <br />

              <span
                className="
                  text-transparent
                  bg-clip-text
                  bg-gradient-to-r
                  from-violet-500
                  to-purple-400
                "
              >
                Recommended by AI
              </span>
            </h1>

            {/* ========================================================= */}
            {/* Rotating AI Message */}
            {/* ========================================================= */}

            <div className="h-[30px] mb-6 overflow-hidden">
              <p
                key={messageIndex}
                className="
                  text-violet-600
                  text-sm
                  md:text-base
                  font-medium
                  animate-fade-in
                "
              >
                {rotatingMessages[messageIndex]}
              </p>
            </div>

            {/* ========================================================= */}
            {/* Description */}
            {/* ========================================================= */}

            <p
              className="
                text-lg
                text-slate-600
                mb-8
                max-w-md
                leading-relaxed
              "
            >
              Our AI-powered recommendation system adapts to
              your browsing behavior and continuously surfaces
              products aligned with your evolving interests.
            </p>

          </div>

          {/* ========================================================= */}
          {/* Right Visual Grid */}
          {/* ========================================================= */}

          <div className="hidden md:block relative">

            {/* Ambient Background Shapes */}

            <div
              className="
                absolute
                top-1/4
                left-1/4
                w-64
                h-64
                rounded-full
                bg-violet-300
                blur-3xl
                opacity-20
                animate-pulse
              "
            />

            <div
              className="
                absolute
                bottom-1/4
                right-1/4
                w-56
                h-56
                rounded-full
                bg-indigo-300
                blur-3xl
                opacity-20
                animate-pulse
              "
              style={{ animationDelay: '1200ms' }}
            />

            {/* Product Grid */}

            <div className="relative grid grid-cols-2 gap-4">

              <div className="space-y-4">

                <div
                  className="
                    rounded-2xl
                    overflow-hidden
                    shadow-xl
                    bg-white/70
                    backdrop-blur-md
                    transform
                    translate-y-8
                    transition-transform
                    duration-500
                    hover:-translate-y-1
                  "
                >
                  <img
                    src="https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=500&h=500&fit=crop"
                    alt="Smart Watch"
                    className="w-full h-auto"
                  />
                </div>

                <div
                  className="
                    rounded-2xl
                    overflow-hidden
                    shadow-xl
                    bg-white/70
                    backdrop-blur-md
                    transition-transform
                    duration-500
                    hover:-translate-y-1
                  "
                >
                  <img
                    src="https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=500&h=500&fit=crop"
                    alt="Sunglasses"
                    className="w-full h-auto"
                  />
                </div>

              </div>

              <div className="space-y-4">

                <div
                  className="
                    rounded-2xl
                    overflow-hidden
                    shadow-xl
                    bg-white/70
                    backdrop-blur-md
                    transition-transform
                    duration-500
                    hover:-translate-y-1
                  "
                >
                  <img
                    src="https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500&h=500&fit=crop"
                    alt="Sneakers"
                    className="w-full h-auto"
                  />
                </div>

                <div
                  className="
                    rounded-2xl
                    overflow-hidden
                    shadow-xl
                    bg-white/70
                    backdrop-blur-md
                    transition-transform
                    duration-500
                    hover:-translate-y-1
                  "
                >
                  <img
                    src="https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&h=500&fit=crop"
                    alt="Headphones"
                    className="w-full h-auto"
                  />
                </div>

              </div>

            </div>
          </div>
        </div>
      </div>

      {/* ========================================================= */}
      {/* Wave Divider */}
      {/* ========================================================= */}

      <div className="absolute bottom-0 left-0 right-0">
        <svg
          xmlns="http://www.w3.org/2000/svg"
          viewBox="0 0 1440 120"
          className="fill-white dark:fill-[#0f172a] transition-colors duration-500"
        >
          <path d="M0,96L60,80C120,64,240,32,360,26.7C480,21,600,43,720,58.7C840,75,960,85,1080,80C1200,75,1320,53,1380,42.7L1440,32L1440,120L1380,120C1320,120,1200,120,1080,120C960,120,840,120,720,120C600,120,480,120,360,120C240,120,120,120,60,120L0,120Z" />
        </svg>
      </div>
    </section>
  );
};

export default Hero;