import React,{useState} from 'react';
import {Link,useNavigate} from 'react-router-dom';
import {Input} from "@/components/ui/input";
import {Button} from "@/components/ui/button";
import {Search,Menu,X} from "lucide-react";
import ActiveSignalsPanel from "@/components/signals/ActiveSignalsPanel";

const Navbar=()=>{

  const [isMenuOpen,setIsMenuOpen]=useState(false);

  const [searchQuery,setSearchQuery]=useState('');

  const navigate=useNavigate();

  const handleSearch=(e:React.FormEvent)=>{
    e.preventDefault();

    if(searchQuery.trim()){

      navigate('/',{
        state:{
          searchQuery:searchQuery.trim()
        }
      });

      setSearchQuery('');
    }
  };

  const handleSearchKeyDown=(e:React.KeyboardEvent)=>{
    if(e.key==='Enter' && searchQuery.trim()){

      e.preventDefault();

      navigate('/',{
        state:{
          searchQuery:searchQuery.trim()
        }
      });

      setSearchQuery('');
    }
  };

  const scrollToSection=(sectionId:string)=>{
    const element=document.getElementById(sectionId);

    if(element){
      element.scrollIntoView({
        behavior:'smooth'
      });
    }

    setIsMenuOpen(false);
  };

  const toggleMenu=()=>{
    setIsMenuOpen(!isMenuOpen);
  };

  return(

    <>

      <nav
        className="
          sticky
          top-0
          z-50
          border-b
          border-slate-200/60
          bg-white/85
          backdrop-blur-xl
        "
      >

        <div
          className="
            container-custom
            py-4
            flex
            items-center
            justify-between
          "
        >

          {/* Logo */}

          <Link
            to="/"
            className="flex items-center space-x-3"
          >

            <div
              className="
                h-9
                w-9
                rounded-2xl
                bg-gradient-to-r
                from-primary
                to-secondary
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

            <div className="hidden sm:block">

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

          {/* Desktop Search */}

          <form
            onSubmit={handleSearch}
            className="
              hidden
              md:flex
              flex-1
              max-w-md
              mx-6
            "
          >

            <div className="relative w-full">

              <Input
                type="text"
                placeholder="Search for products..."
                className="
                  h-11
                  rounded-2xl
                  border-slate-200
                  bg-white
                  pl-11
                  pr-4
                  shadow-sm
                  focus:border-primary
                  focus:ring-primary
                "
                value={searchQuery}
                onChange={(e)=>setSearchQuery(e.target.value)}
                onKeyDown={handleSearchKeyDown}
              />

              <Search
                className="
                  absolute
                  left-3
                  top-1/2
                  -translate-y-1/2
                  text-gray-400
                  h-4
                  w-4
                "
              />

            </div>

            <Button
              type="submit"
              className="
                ml-2
                rounded-2xl
                bg-primary
                hover:bg-secondary
              "
            >
              Search
            </Button>

          </form>

          {/* Desktop Nav */}

          <div
            className="
              hidden
              md:flex
              items-center
              gap-6
            "
          >

            <button
              onClick={()=>scrollToSection('top-ai-picks')}
              className="
                text-[15px]
                font-medium
                text-slate-600
                hover:text-primary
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
                hover:text-primary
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
                hover:text-primary
                transition-colors
              "
            >
              Might Like
            </button>

            <ActiveSignalsPanel/>

          </div>

          {/* Mobile Menu Button */}

          <button
            className="
              md:hidden
              text-gray-600
              focus:outline-none
            "
            onClick={toggleMenu}
            aria-label="Toggle menu"
          >

            {isMenuOpen
              ? <X className="h-6 w-6"/>
              : <Menu className="h-6 w-6"/>
            }

          </button>

        </div>

        {/* Mobile Search */}

        <div className="md:hidden px-4 pb-4">

          <form
            onSubmit={handleSearch}
            className="flex"
          >

            <div className="relative w-full">

              <Input
                type="text"
                placeholder="Search for products..."
                className="
                  h-11
                  rounded-2xl
                  border-slate-200
                  pl-11
                  pr-4
                  shadow-sm
                "
                value={searchQuery}
                onChange={(e)=>setSearchQuery(e.target.value)}
                onKeyDown={handleSearchKeyDown}
              />

              <Search
                className="
                  absolute
                  left-3
                  top-1/2
                  -translate-y-1/2
                  text-gray-400
                  h-4
                  w-4
                "
              />

            </div>

            <Button
              type="submit"
              className="
                ml-2
                rounded-2xl
                bg-primary
                hover:bg-secondary
              "
            >
              <Search className="h-4 w-4"/>
            </Button>

          </form>

        </div>

        {/* Mobile Menu */}

        {isMenuOpen && (

          <div
            className="
              md:hidden
              bg-white
              border-t
              py-5
              px-6
              shadow-lg
            "
          >

            <div className="flex flex-col gap-5">

              <button
                onClick={()=>scrollToSection('top-ai-picks')}
                className="
                  text-left
                  font-medium
                  text-slate-700
                  hover:text-primary
                  transition-colors
                "
              >
                AI Picks
              </button>

              <button
                onClick={()=>scrollToSection('popular-products')}
                className="
                  text-left
                  font-medium
                  text-slate-700
                  hover:text-primary
                  transition-colors
                "
              >
                Popular Products
              </button>

              <button
                onClick={()=>scrollToSection('you-might-like')}
                className="
                  text-left
                  font-medium
                  text-slate-700
                  hover:text-primary
                  transition-colors
                "
              >
                Might Like
              </button>

              <div className="pt-1">
                <ActiveSignalsPanel/>
              </div>

            </div>

          </div>

        )}

      </nav>

    </>

  );
};

export default Navbar;