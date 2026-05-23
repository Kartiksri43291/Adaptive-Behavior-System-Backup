import React from 'react';
import {Link} from 'react-router-dom';
import {Linkedin} from 'lucide-react';

const Footer=()=>{

  const scrollToSection=(sectionId:string)=>{
    const element=document.getElementById(sectionId);

    if(element){
      element.scrollIntoView({
        behavior:'smooth'
      });
    }
  };

  return(

    <footer className="bg-[#fafafa] border-t border-slate-200">

      <div className="container-custom py-14">

        <div
          className="
            flex
            flex-col
            md:flex-row
            md:items-center
            md:justify-between
            gap-10
          "
        >

          {/* Left */}

          <div className="max-w-lg">

            <Link
              to="/"
              className="flex items-center gap-3 mb-5"
            >

              <div
                className="
                  h-10
                  w-10
                  rounded-2xl
                  bg-gradient-to-br
                  from-violet-500
                  to-purple-400
                  flex
                  items-center
                  justify-center
                  shadow-sm
                "
              >
                <span className="text-white font-semibold text-sm">
                  AR
                </span>
              </div>

              <div>

                <p
                  className="
                    text-[22px]
                    font-semibold
                    tracking-tight
                    text-slate-900
                  "
                >
                  AiRecommends
                </p>

                <p
                  className="
                    text-xs
                    text-slate-500
                    -mt-1
                  "
                >
                  Personalized Product Discovery
                </p>

              </div>

            </Link>

            <p
              className="
                text-[15px]
                leading-7
                text-slate-600
                max-w-md
              "
            >
              AI-powered ecommerce recommendation system adapting to
              user interests through behavioral understanding and
              semantic personalization.
            </p>

          </div>

          {/* Right */}

          <div
            className="
              flex
              flex-col
              items-start
              md:items-end
              gap-5
            "
          >

            <div className="flex items-center gap-6">

              <button
                onClick={()=>scrollToSection('top-ai-picks')}
                className="
                  text-[15px]
                  font-medium
                  text-slate-600
                  hover:text-violet-600
                  transition-colors
                "
              >
                AI Picks
              </button>

              <button
                onClick={()=>scrollToSection('popular-products')}
                className="
                  text-[15px]
                  font-medium
                  text-slate-600
                  hover:text-violet-600
                  transition-colors
                "
              >
                Popular
              </button>

              <button
                onClick={()=>scrollToSection('you-might-like')}
                className="
                  text-[15px]
                  font-medium
                  text-slate-600
                  hover:text-violet-600
                  transition-colors
                "
              >
                Might Like
              </button>

            </div>

            <a
              href="https://www.linkedin.com/in/kartik-srivastava-462609285/"
              target="_blank"
              rel="noopener noreferrer"
              className="
                h-11
                w-11
                rounded-xl
                border
                border-slate-200
                bg-white
                flex
                items-center
                justify-center
                text-slate-600
                hover:text-violet-600
                hover:border-violet-200
                transition-all
                shadow-sm
              "
            >
              <Linkedin className="h-5 w-5"/>
            </a>

          </div>

        </div>

        {/* Bottom */}

        <div
          className="
            border-t
            border-slate-200
            mt-12
            pt-6
            text-center
          "
        >

          <p
            className="
              text-sm
              text-slate-500
            "
          >
            © {new Date().getFullYear()} AiRecommends. All rights reserved.
          </p>

        </div>

      </div>

    </footer>

  );
};

export default Footer;