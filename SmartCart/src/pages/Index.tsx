
import React, { useState, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import Hero from '@/components/home/Hero';
import TopAIPicks from '@/components/home/TopAIPicks';
// import FeaturedCollections from '@/components/home/FeaturedCollections';
import PopularProducts from '@/components/home/PopularProducts';
import YouMightLike from '@/components/home/YouMightLike';
import SearchResults from '@/components/search/SearchResults';

const Index = () => {
  const [searchQuery, setSearchQuery] = useState('');
  const [showSearchResults, setShowSearchResults] = useState(false);
  const location = useLocation();

  useEffect(() => {
    if (location.state?.searchQuery) {
      setSearchQuery(location.state.searchQuery);
      setShowSearchResults(true);
    }
  }, [location.state]);

  const clearSearch = () => {
    setSearchQuery('');
    setShowSearchResults(false);
  };

  return (
    <div className="animate-fade-in">
      {showSearchResults ? (
        <SearchResults query={searchQuery} onClearSearch={clearSearch} />
      ) : (
        <>
          <Hero />
          <TopAIPicks />
          <PopularProducts />
          <YouMightLike />
        </>
      )}
    </div>
  );
};

export default Index;
